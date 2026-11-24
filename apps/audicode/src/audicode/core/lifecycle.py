"""FastAPI startup and shutdown lifespan orchestration."""

import asyncio
import logging
import os
from contextlib import asynccontextmanager
from datetime import datetime, timedelta

from audicode.core.constants import AUTH_FILE
from audicode.core.mode_config import is_consent_mode

logger = logging.getLogger(__name__)


def build_lifespan(
    *,
    webhook_manager,
    mcp_manager,
    task_scheduler,
    model_discovery,
    skills_manager,
    upload_cleanup_func,
):
    """Construct the FastAPI lifespan context manager with explicit service references."""
    upload_cleanup_task = None

    async def _startup_event(app) -> None:
        nonlocal upload_cleanup_task
        logger.info("Application starting up...")
        webhook_manager.set_loop(asyncio.get_running_loop())

        # Wipe any leftover incognito sessions from previous process — they're
        # ephemeral by design and must not survive a restart.
        try:
            from audicode.database.database import ChatMessage as _DbMsg, Session as _DbSess, SessionLocal as _SL
            _db = _SL()
            try:
                _ghosts = _db.query(_DbSess).filter(_DbSess.name.in_(("Nobody", "Incognito"))).all()
                for _g in _ghosts:
                    _db.query(_DbMsg).filter(_DbMsg.session_id == _g.id).delete()
                    _db.delete(_g)
                if _ghosts:
                    _db.commit()
                    logger.info(f"Purged {len(_ghosts)} leftover incognito session(s)")
            finally:
                _db.close()
        except Exception as e:
            logger.debug(f"Incognito purge skipped: {e}")

        _startup_tasks: list[asyncio.Task] = getattr(app.state, "_startup_tasks", [])
        app.state._startup_tasks = _startup_tasks
        if upload_cleanup_func:
            upload_cleanup_task = asyncio.create_task(upload_cleanup_func())

        try:
            from audicode.agent.bg_monitor import start_bg_monitor
            _startup_tasks.append(start_bg_monitor())
        except Exception as _e:
            logger.warning("Failed to start background-job monitor: %s", _e)

        async def _startup_mcp_connections():
            try:
                from audicode.mcp.builtin_mcp import register_builtin_servers
                await register_builtin_servers(mcp_manager)
            except BaseException as e:
                logger.warning(f"Built-in MCP registration failed (non-critical): {type(e).__name__}: {e}")
            try:
                await asyncio.wait_for(mcp_manager.connect_all_enabled(), timeout=20)
            except asyncio.TimeoutError:
                logger.warning("User MCP startup timed out (non-critical)")
            except BaseException as e:
                logger.warning(f"MCP startup failed (non-critical): {type(e).__name__}: {e}")

        _startup_tasks.append(asyncio.create_task(_startup_mcp_connections()))

        async def _warmup_tool_index():
            try:
                from audicode.agent.tool_index import get_tool_index
                idx = await asyncio.to_thread(get_tool_index)
                if idx:
                    await asyncio.to_thread(idx.get_tools_for_query, "warmup", 8)
                    logger.info("[startup] Tool index pre-warmed")
            except Exception as e:
                logger.warning(f"Tool index warmup failed (non-critical): {type(e).__name__}: {e}")

        _startup_tasks.append(asyncio.create_task(_warmup_tool_index()))

        async def _warmup_endpoints():
            try:
                import httpx
                urls = (
                    await asyncio.to_thread(model_discovery.warmup_ping_urls)
                    if model_discovery else []
                )
                for url in urls:
                    try:
                        async with httpx.AsyncClient(timeout=5.0) as client:
                            await client.get(url)
                        logger.info(f"Warmup ping OK: {url}")
                    except Exception as e:
                        logger.debug(f"Warmup ping failed for endpoint: {e}")
            except Exception as e:
                logger.debug(f"Warmup ping skipped: {e}")

        _startup_tasks.append(asyncio.create_task(_warmup_endpoints()))

        _keepalive_enabled = str(os.getenv("ODYSSEUS_MODEL_KEEPALIVE", "")).lower() in {"1", "true", "yes", "on"}
        if _keepalive_enabled:
            async def _keepalive_loop():
                while True:
                    try:
                        await asyncio.sleep(60)
                        await _warmup_endpoints()
                    except Exception as e:
                        logger.warning(f"Keepalive loop error: {e}")
                        await asyncio.sleep(300)

            _startup_tasks.append(asyncio.create_task(_keepalive_loop()))

        async def _ensure_default_tasks():
            owners = set()
            try:
                import json as _json
                with open(AUTH_FILE, encoding="utf-8") as f:
                    users = _json.load(f).get("users", {})
                owners.update(users.keys())
            except Exception as e:
                logger.debug(f"Default task auth-owner scan: {e}")

            try:
                from audicode.agent.task_scheduler import HOUSEKEEPING_DEFAULTS
                from audicode.database.database import ScheduledTask, SessionLocal
                builtin_names = []
                for defs in HOUSEKEEPING_DEFAULTS.values():
                    builtin_names.append(defs["name"])
                    builtin_names.extend(defs.get("legacy_names") or [])
                db_seed = SessionLocal()
                try:
                    rows = db_seed.query(ScheduledTask.owner).filter(
                        (ScheduledTask.action.in_(list(HOUSEKEEPING_DEFAULTS.keys())))
                        | (ScheduledTask.name.in_(builtin_names))
                    ).distinct().all()
                    owners.update(row[0] for row in rows if row[0])
                finally:
                    db_seed.close()
            except Exception as e:
                logger.debug(f"Default task existing-owner scan: {e}")

            try:
                for uname in sorted(owners):
                    try:
                        await task_scheduler.ensure_defaults(uname)
                    except Exception as e:
                        logger.debug(f"ensure_defaults({uname}): {e}")
            except Exception as e:
                logger.debug(f"Default tasks: {e}")

        if not is_consent_mode():
            await _ensure_default_tasks()
        else:
            logger.info("Consent mode active: skipped _ensure_default_tasks.")

        try:
            import json as _json
            with open(AUTH_FILE, encoding="utf-8") as f:
                users = _json.load(f).get("users", {})
            primary_owner = None
            for uname, udata in users.items():
                if udata.get("is_admin") is True:
                    primary_owner = uname
                    break
            if not primary_owner and users:
                primary_owner = next(iter(users))
            if primary_owner:
                changed = skills_manager.backfill_owner(primary_owner, set(users.keys()))
                if changed:
                    logger.info("Assigned %s legacy skill file(s) to %s", changed, primary_owner)
        except Exception as e:
            logger.debug(f"Skill owner backfill skipped: {e}")

        _tasks_inprocess = os.environ.get("ODYSSEUS_INPROCESS_TASKS", "1").strip().lower()
        if not is_consent_mode() and _tasks_inprocess not in ("0", "false", "no", "off", ""):
            await task_scheduler.start()
        else:
            logger.info("Task scheduler disabled (consent mode or ODYSSEUS_INPROCESS_TASKS=0).")

        async def _null_owner_sweep_loop():
            while True:
                try:
                    await asyncio.sleep(3600)
                    from audicode.database.migrations import _migrate_assign_legacy_owner
                    await asyncio.to_thread(_migrate_assign_legacy_owner)
                except Exception as e:
                    logger.debug(f"Null-owner sweep skipped: {e}")
                    await asyncio.sleep(3600)

        if not is_consent_mode():
            _startup_tasks.append(asyncio.create_task(_null_owner_sweep_loop()))

        async def _skill_audit_nightly_loop():
            while True:
                try:
                    from audicode.core.settings import get_setting
                    hour = int(get_setting("skill_audit_hour", 2) or 2)
                except Exception:
                    hour = 2
                now = datetime.now()
                nxt = now.replace(hour=hour % 24, minute=0, second=0, microsecond=0)
                if nxt <= now:
                    nxt += timedelta(days=1)
                await asyncio.sleep(max(60, (nxt - now).total_seconds()))
                try:
                    from audicode.core.settings import get_setting
                    if not get_setting("skill_audit_nightly", True):
                        continue
                    batch = int(get_setting("skill_audit_batch", 8) or 8)
                    from audicode.api.routes.skills_routes import run_scheduled_skill_audit
                    await run_scheduled_skill_audit(skills_manager, owner=None, max_skills=batch)
                except Exception as e:
                    logger.warning(f"Nightly skill audit failed: {e}")

        if not is_consent_mode():
            _startup_tasks.append(asyncio.create_task(_skill_audit_nightly_loop()))

        if not is_consent_mode():
            from audicode.features.cookbook.cookbook_serve_lifecycle import cookbook_serve_lifecycle_loop
            _startup_tasks.append(asyncio.create_task(cookbook_serve_lifecycle_loop()))

        logger.info("Application startup complete")

    async def _shutdown_event() -> None:
        logger.info("Application shutting down...")
        if upload_cleanup_task:
            upload_cleanup_task.cancel()
            try:
                await upload_cleanup_task
            except asyncio.CancelledError:
                pass
        try:
            await task_scheduler.stop()
        except Exception:
            pass
        try:
            await webhook_manager.close()
        except Exception as e:
            logger.warning(f"Webhook manager shutdown error: {e}")
        try:
            await mcp_manager.disconnect_all()
        except Exception as e:
            logger.warning(f"MCP shutdown error: {e}")
        logger.info("Application shutdown complete")

    @asynccontextmanager
    async def _lifespan(app):
        await _startup_event(app)
        yield
        await _shutdown_event()

    return _lifespan
