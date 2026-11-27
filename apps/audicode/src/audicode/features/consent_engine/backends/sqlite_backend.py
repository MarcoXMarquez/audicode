"""Local SQLite + FTS5 + PostgreSQL sync backend for Consent Engine."""

import json
import logging
import os
import sqlite3
from typing import Any, Dict, List, Optional

from ..normalize import norm, strip_accents
from .base import ConsentBackend, DEFAULT_DB_PATH

logger = logging.getLogger("consent_engine.backends")
_PG_REACHABLE: Optional[bool] = None


class LocalSQLiteBackend(ConsentBackend):
    def __init__(self, db_path: Optional[str] = None):
        self.db_path = db_path or os.getenv("CONSENT_SQLITE_PATH", DEFAULT_DB_PATH)
        os.makedirs(os.path.dirname(os.path.abspath(self.db_path)), exist_ok=True)
        self._init_tables()

    def _get_connection(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _init_tables(self) -> None:
        with self._get_connection() as conn:
            cur = conn.cursor()
            # 1. Documents
            cur.execute("""
            CREATE TABLE IF NOT EXISTS ce_documents (
                code TEXT PRIMARY KEY,
                current_version TEXT,
                name TEXT,
                category TEXT,
                status TEXT DEFAULT 'A',
                responsible TEXT,
                approved_at TEXT,
                content_md TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
            """)

            # 2. Processes
            cur.execute("""
            CREATE TABLE IF NOT EXISTS ce_processes (
                code TEXT PRIMARY KEY,
                name TEXT,
                type TEXT,
                area TEXT,
                responsible TEXT,
                objective TEXT,
                status TEXT DEFAULT 'A',
                requires_consent INTEGER,
                legal_basis TEXT
            )
            """)

            # 3. Assets
            cur.execute("""
            CREATE TABLE IF NOT EXISTS ce_assets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                process TEXT,
                name TEXT,
                description TEXT,
                owner TEXT,
                custodians TEXT,
                location TEXT,
                category TEXT,
                classification TEXT,
                usage_frequency TEXT,
                is_data_asset INTEGER DEFAULT 1,
                confidentiality TEXT,
                integrity TEXT,
                availability TEXT,
                cid_method TEXT,
                weight_confidentiality REAL,
                weight_integrity REAL,
                weight_availability REAL,
                asset_value REAL,
                times_compromised INTEGER DEFAULT 0,
                processes_affected TEXT,
                loss_range TEXT,
                relevance TEXT
            )
            """)

            # 4. Consents
            cur.execute("""
            CREATE TABLE IF NOT EXISTS ce_consents (
                consent_code TEXT PRIMARY KEY,
                data_subject_id TEXT,
                data_subject_name TEXT,
                email TEXT,
                phone TEXT,
                purpose TEXT,
                purpose_category TEXT,
                legal_basis TEXT,
                privacy_notice_version TEXT,
                capture_method TEXT DEFAULT 'D',
                granted_at TEXT,
                expires_at TEXT,
                revoked_at TEXT,
                evidence_type TEXT DEFAULT 'DIGITAL',
                ip_address TEXT,
                evidence_url TEXT,
                observations TEXT,
                status TEXT DEFAULT 'O',
                evidence_file_name TEXT,
                evidence_hash TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                updated_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
            """)

            # 5. Consent History
            cur.execute("""
            CREATE TABLE IF NOT EXISTS ce_consent_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                consent_code TEXT,
                action TEXT,
                actor TEXT DEFAULT 'sistema',
                details TEXT,
                timestamp TEXT DEFAULT CURRENT_TIMESTAMP
            )
            """)

            # 6. Document Fragments (for RAG / FTS5)
            cur.execute("""
            CREATE TABLE IF NOT EXISTS ce_doc_fragments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                doc_code TEXT,
                section_title TEXT,
                fragment_text TEXT
            )
            """)

            # FTS5 Index with unaccented tokenization
            try:
                cur.execute("""
                CREATE VIRTUAL TABLE IF NOT EXISTS ce_doc_fragments_fts USING fts5(
                    doc_code,
                    section_title,
                    fragment_text,
                    tokenize='unicode61 remove_diacritics 2'
                )
                """)
            except Exception as e:
                logger.warning("FTS5 table creation fallback: %s", e)

            # 6b. 3-Namespace Isolated RAG Documents
            cur.execute("""
            CREATE TABLE IF NOT EXISTS ce_rag_docs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                namespace TEXT NOT NULL,
                doc_code TEXT NOT NULL,
                title TEXT,
                content TEXT NOT NULL,
                is_blank_template INTEGER DEFAULT 0,
                metadata_json TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(namespace, doc_code)
            )
            """)

            # 7. Findings
            cur.execute("""
            CREATE TABLE IF NOT EXISTS ce_findings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                run_id TEXT,
                target_code TEXT,
                rule_id TEXT,
                severity TEXT,
                message TEXT,
                details_json TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
            """)

            # 8. Settings
            cur.execute("""
            CREATE TABLE IF NOT EXISTS ce_settings (
                key TEXT PRIMARY KEY,
                value TEXT,
                updated_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
            """)

            conn.commit()

    def upsert_document(self, doc: Dict[str, Any]) -> None:
        with self._get_connection() as conn:
            cur = conn.cursor()
            cur.execute("""
            INSERT INTO ce_documents (code, current_version, name, category, status, responsible, approved_at, content_md)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(code) DO UPDATE SET
                current_version = excluded.current_version,
                name = excluded.name,
                category = excluded.category,
                status = excluded.status,
                responsible = excluded.responsible,
                approved_at = excluded.approved_at,
                content_md = COALESCE(excluded.content_md, ce_documents.content_md)
            """, (
                doc.get("code"),
                doc.get("current_version") or "v1.0",
                doc.get("name") or "",
                doc.get("category") or "",
                doc.get("status") or "A",
                doc.get("responsible") or "",
                str(doc.get("approved_at") or "")[:10] or None,
                doc.get("content_md")
            ))
            conn.commit()

    def index_doc_fragments(self, doc_code: str, fragments: List[Dict[str, str]]) -> None:
        with self._get_connection() as conn:
            cur = conn.cursor()
            cur.execute("DELETE FROM ce_doc_fragments WHERE doc_code = ?", (doc_code,))
            try:
                cur.execute("DELETE FROM ce_doc_fragments_fts WHERE doc_code = ?", (doc_code,))
            except Exception:
                pass

            for f in fragments:
                title = f.get("section_title") or ""
                text = f.get("fragment_text") or ""
                cur.execute(
                    "INSERT INTO ce_doc_fragments (doc_code, section_title, fragment_text) VALUES (?, ?, ?)",
                    (doc_code, title, text)
                )
                try:
                    cur.execute(
                        "INSERT INTO ce_doc_fragments_fts (doc_code, section_title, fragment_text) VALUES (?, ?, ?)",
                        (doc_code, title, text)
                    )
                except Exception:
                    pass
            conn.commit()

    def upsert_process(self, proc: Dict[str, Any]) -> None:
        with self._get_connection() as conn:
            cur = conn.cursor()
            req_c = 1 if proc.get("requires_consent") is True else (0 if proc.get("requires_consent") is False else None)
            cur.execute("""
            INSERT INTO ce_processes (code, name, type, area, responsible, objective, status, requires_consent, legal_basis)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(code) DO UPDATE SET
                name = excluded.name,
                type = excluded.type,
                area = excluded.area,
                responsible = excluded.responsible,
                objective = excluded.objective,
                status = excluded.status,
                requires_consent = COALESCE(excluded.requires_consent, ce_processes.requires_consent),
                legal_basis = COALESCE(excluded.legal_basis, ce_processes.legal_basis)
            """, (
                proc.get("code"),
                proc.get("name") or "",
                proc.get("type") or "",
                proc.get("area") or "",
                proc.get("responsible") or "",
                proc.get("objective") or "",
                proc.get("status") or "A",
                req_c,
                proc.get("legal_basis")
            ))
            conn.commit()

    def upsert_asset(self, asset: Dict[str, Any]) -> None:
        with self._get_connection() as conn:
            cur = conn.cursor()
            is_data = 1 if asset.get("is_data_asset") in (True, "SI", 1, "1") else 0
            cur.execute("""
            INSERT INTO ce_assets (
                process, name, description, owner, custodians, location, category, classification,
                usage_frequency, is_data_asset, confidentiality, integrity, availability, cid_method,
                weight_confidentiality, weight_integrity, weight_availability, asset_value,
                times_compromised, processes_affected, loss_range, relevance
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                asset.get("process") or "",
                asset.get("name") or "",
                asset.get("description"),
                asset.get("owner"),
                asset.get("custodians"),
                asset.get("location"),
                asset.get("category"),
                asset.get("classification"),
                asset.get("usage_frequency"),
                is_data,
                asset.get("confidentiality"),
                asset.get("integrity"),
                asset.get("availability"),
                asset.get("cid_method"),
                float(asset["weight_confidentiality"]) if asset.get("weight_confidentiality") is not None else None,
                float(asset["weight_integrity"]) if asset.get("weight_integrity") is not None else None,
                float(asset["weight_availability"]) if asset.get("weight_availability") is not None else None,
                float(asset["asset_value"]) if asset.get("asset_value") is not None else None,
                int(asset.get("times_compromised") or 0),
                asset.get("processes_affected"),
                asset.get("loss_range"),
                asset.get("relevance")
            ))
            conn.commit()

    def upsert_consent(self, consent: Dict[str, Any]) -> Dict[str, Any]:
        with self._get_connection() as conn:
            cur = conn.cursor()
            code = consent.get("consent_code")
            cur.execute("""
            INSERT INTO ce_consents (
                consent_code, data_subject_id, data_subject_name, email, phone, purpose,
                purpose_category, legal_basis, privacy_notice_version, capture_method,
                granted_at, expires_at, revoked_at, evidence_type, ip_address, evidence_url,
                observations, status, evidence_file_name, evidence_hash, updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
            ON CONFLICT(consent_code) DO UPDATE SET
                data_subject_id = excluded.data_subject_id,
                data_subject_name = excluded.data_subject_name,
                email = excluded.email,
                phone = excluded.phone,
                purpose = excluded.purpose,
                purpose_category = excluded.purpose_category,
                legal_basis = excluded.legal_basis,
                privacy_notice_version = excluded.privacy_notice_version,
                capture_method = excluded.capture_method,
                granted_at = excluded.granted_at,
                expires_at = excluded.expires_at,
                revoked_at = excluded.revoked_at,
                evidence_type = excluded.evidence_type,
                ip_address = excluded.ip_address,
                evidence_url = excluded.evidence_url,
                observations = excluded.observations,
                status = excluded.status,
                evidence_file_name = excluded.evidence_file_name,
                evidence_hash = excluded.evidence_hash,
                updated_at = CURRENT_TIMESTAMP
            """, (
                code,
                consent.get("data_subject_id"),
                consent.get("data_subject_name"),
                consent.get("email"),
                consent.get("phone"),
                consent.get("purpose"),
                consent.get("purpose_category"),
                consent.get("legal_basis"),
                consent.get("privacy_notice_version"),
                consent.get("capture_method") or "D",
                consent.get("granted_at"),
                consent.get("expires_at"),
                consent.get("revoked_at"),
                consent.get("evidence_type") or "DIGITAL",
                consent.get("ip_address"),
                consent.get("evidence_url"),
                consent.get("observations"),
                consent.get("status") or "O",
                consent.get("evidence_file_name"),
                consent.get("evidence_hash"),
            ))
            conn.commit()
            self._sync_consent_to_postgres(consent)
            return self.get_consent_by_code(code)

    def _sync_consent_to_postgres(self, consent: Dict[str, Any]) -> None:
        global _PG_REACHABLE
        if os.getenv("SKIP_PG_SYNC") == "1" or _PG_REACHABLE is False:
            return
        pg_dsn = os.getenv("GESTITEL_DATABASE_URL") or (
            os.getenv("DATABASE_URL") if (os.getenv("DATABASE_URL") or "").startswith("postgres") else "postgresql://gestitel:gestitel_password@localhost:5433/gestitel_db"
        )
        try:
            import psycopg2
            with psycopg2.connect(pg_dsn, connect_timeout=1, options="-c search_path=demo,public") as pg_conn:
                _PG_REACHABLE = True
                with pg_conn.cursor() as pg_cur:
                    code = consent.get("consent_code")
                    status = str(consent.get("status") or "O")[:1].upper()
                    obs = consent.get("observations") or ""
                    revoked_at = consent.get("revoked_at")
                    reason = consent.get("revoked_reason") or "Actualizado desde AudiCode PIMS"

                    pg_cur.execute("SELECT id FROM demo.core_consent WHERE consent_code = %s;", (code,))
                    row = pg_cur.fetchone()
                    if row:
                        cid = row[0]
                        pg_cur.execute("""
                            UPDATE demo.core_consent SET
                                status = %s,
                                observations = %s,
                                revoked_at = %s,
                                revoked_reason = %s,
                                updated_at = NOW()
                            WHERE id = %s;
                        """, (status, obs, revoked_at, reason, cid))
                        try:
                            pg_cur.execute("""
                                INSERT INTO demo.core_consenthistory (
                                    consent_id, status, capture_method, actor, reason, note, changed_at
                                ) VALUES (%s, %s, %s, %s, %s, %s, NOW());
                            """, (cid, status, consent.get("capture_method") or "D", "AudiCode PIMS", reason, obs))
                        except Exception as e_hist:
                            logger.warning(f"Error registrando historial PostgreSQL: {e_hist}")
                    pg_conn.commit()
        except Exception as e:
            _PG_REACHABLE = False
            logger.warning(f"Error sincronizando con PostgreSQL GESTITEL: {e}")

    def _pull_from_postgres_if_available(self) -> None:
        global _PG_REACHABLE
        if os.getenv("SKIP_PG_SYNC") == "1" or _PG_REACHABLE is False:
            return
        pg_dsn = os.getenv("GESTITEL_DATABASE_URL") or (
            os.getenv("DATABASE_URL") if (os.getenv("DATABASE_URL") or "").startswith("postgres") else "postgresql://gestitel:gestitel_password@localhost:5433/gestitel_db"
        )
        try:
            import psycopg2
            from psycopg2.extras import RealDictCursor
            with psycopg2.connect(pg_dsn, connect_timeout=1, options="-c search_path=demo,public") as pg_conn:
                _PG_REACHABLE = True
                with pg_conn.cursor(cursor_factory=RealDictCursor) as pg_cur:
                    pg_cur.execute("""
                        SELECT consent_code, data_subject_id, data_subject_name, email, phone,
                               purpose, purpose_category, legal_basis, privacy_notice_version,
                               capture_method, granted_at, expires_at, revoked_at, evidence_type,
                               ip_address, evidence_url, observations, status, evidence_file_name,
                               evidence_hash
                        FROM demo.core_consent
                        WHERE is_deleted = false;
                    """)
                    rows = pg_cur.fetchall()
                    if rows:
                        with self._get_connection() as conn:
                            cur = conn.cursor()
                            for r in rows:
                                cur.execute("""
                                    INSERT INTO ce_consents (
                                        consent_code, data_subject_id, data_subject_name, email, phone,
                                        purpose, purpose_category, legal_basis, privacy_notice_version,
                                        capture_method, granted_at, expires_at, revoked_at, evidence_type,
                                        ip_address, evidence_url, observations, status, evidence_file_name,
                                        evidence_hash, updated_at
                                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
                                    ON CONFLICT(consent_code) DO UPDATE SET
                                        data_subject_id = COALESCE(EXCLUDED.data_subject_id, ce_consents.data_subject_id),
                                        data_subject_name = COALESCE(EXCLUDED.data_subject_name, ce_consents.data_subject_name),
                                        email = COALESCE(EXCLUDED.email, ce_consents.email),
                                        phone = COALESCE(EXCLUDED.phone, ce_consents.phone),
                                        purpose = COALESCE(EXCLUDED.purpose, ce_consents.purpose),
                                        purpose_category = COALESCE(EXCLUDED.purpose_category, ce_consents.purpose_category),
                                        legal_basis = COALESCE(EXCLUDED.legal_basis, ce_consents.legal_basis),
                                        privacy_notice_version = COALESCE(EXCLUDED.privacy_notice_version, ce_consents.privacy_notice_version),
                                        capture_method = COALESCE(EXCLUDED.capture_method, ce_consents.capture_method),
                                        granted_at = COALESCE(EXCLUDED.granted_at, ce_consents.granted_at),
                                        expires_at = COALESCE(EXCLUDED.expires_at, ce_consents.expires_at),
                                        revoked_at = EXCLUDED.revoked_at,
                                        evidence_type = COALESCE(EXCLUDED.evidence_type, ce_consents.evidence_type),
                                        ip_address = COALESCE(EXCLUDED.ip_address, ce_consents.ip_address),
                                        evidence_url = COALESCE(EXCLUDED.evidence_url, ce_consents.evidence_url),
                                        observations = COALESCE(EXCLUDED.observations, ce_consents.observations),
                                        status = EXCLUDED.status,
                                        evidence_file_name = COALESCE(EXCLUDED.evidence_file_name, ce_consents.evidence_file_name),
                                        evidence_hash = COALESCE(EXCLUDED.evidence_hash, ce_consents.evidence_hash),
                                        updated_at = CURRENT_TIMESTAMP;
                                """, (
                                    r["consent_code"], r["data_subject_id"], r["data_subject_name"],
                                    r["email"], r["phone"], r["purpose"], r["purpose_category"],
                                    r["legal_basis"], r["privacy_notice_version"], r["capture_method"] or "D",
                                    str(r["granted_at"]) if r["granted_at"] else None,
                                    str(r["expires_at"]) if r["expires_at"] else None,
                                    str(r["revoked_at"]) if r["revoked_at"] else None,
                                    r["evidence_type"] or "DIGITAL",
                                    r["ip_address"], r["evidence_url"], r["observations"],
                                    r["status"] or "O",
                                    r["evidence_file_name"], r["evidence_hash"]
                                ))
                            pg_codes = [r["consent_code"] for r in rows]
                            placeholders = ",".join("?" for _ in pg_codes)
                            cur.execute(f"DELETE FROM ce_consents WHERE consent_code NOT IN ({placeholders});", pg_codes)

                            # Mirror demo.core_process
                            pg_cur.execute("SELECT code, name, type, area, responsible, objective, status FROM demo.core_process WHERE is_deleted = false;")
                            proc_rows = pg_cur.fetchall()
                            if proc_rows:
                                cur.execute("DELETE FROM ce_processes;")
                                sk_map = {
                                    "M1": ("NO", "Obligación legal (Ley Universitaria N.° 30220 / Ley 29733 Art. 14.1)"),
                                    "S3": ("NO", "Obligación legal / Relación laboral (Ley 29733 Art. 14.5)"),
                                    "S5": ("NO", "Obligación legal / Procedimiento administrativo TUPA (Art. 14.1)"),
                                    "M2": ("SÍ", "Consentimiento expreso (Biometría/Salud Art. 13.5 / Empleo Art. 13)"),
                                    "M3": ("SÍ", "Consentimiento / Interés legítimo académico (Repositorio y Bibliotecas)"),
                                    "M4": ("SÍ", "Consentimiento libre e informado (Extensión Cultural / INFOUNSA)"),
                                    "E6": ("SÍ", "Ejecución de convenio / Consentimiento para transferencias (Art. 15)"),
                                }
                                for pr in proc_rows:
                                    req_c, l_basis = sk_map.get(pr["code"], ("SÍ", "Consentimiento del titular"))
                                    cur.execute(
                                        """
                                        INSERT INTO ce_processes (code, name, type, area, responsible, objective, status, requires_consent, legal_basis)
                                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?);
                                        """,
                                        (pr["code"], pr["name"], pr["type"], pr["area"], pr["responsible"], pr["objective"], pr["status"], req_c, l_basis),
                                    )

                            # Mirror demo.core_document
                            pg_cur.execute("SELECT code, current_version, name, category, status, responsible, approved_at, content_md FROM demo.core_document WHERE is_deleted = false;")
                            doc_rows = pg_cur.fetchall()
                            if doc_rows:
                                cur.execute("DELETE FROM ce_documents;")
                                for dr in doc_rows:
                                    cur.execute(
                                        """
                                        INSERT INTO ce_documents (code, current_version, name, category, status, responsible, approved_at, content_md)
                                        VALUES (?, ?, ?, ?, ?, ?, ?, ?);
                                        """,
                                        (dr["code"], str(dr["current_version"]), dr["name"], dr["category"], dr["status"], dr["responsible"], str(dr["approved_at"]) if dr["approved_at"] else None, dr["content_md"]),
                                    )
                            conn.commit()
        except Exception as e:
            logger.warning(f"Error sincronizando pull desde PostgreSQL: {e}")

    def get_consent_by_code(self, code: str) -> Optional[Dict[str, Any]]:
        self._pull_from_postgres_if_available()
        with self._get_connection() as conn:
            cur = conn.cursor()
            cur.execute("SELECT * FROM ce_consents WHERE consent_code = ?", (code,))
            row = cur.fetchone()
            return dict(row) if row else None

    def find_consent_fuzzy(self, locator: str) -> Optional[Dict[str, Any]]:
        """
        Resolves a consent record using multiple heuristics:
        1. Exact consent_code
        2. Exact data_subject_id (DNI)
        3. Substring in data_subject_name (e.g. 'ria Sofía Quispe Mamani')
        4. Substring in privacy_notice_version
        """
        self._pull_from_postgres_if_available()
        loc = locator.strip()
        loc_norm = norm(loc)
        with self._get_connection() as conn:
            cur = conn.cursor()
            # 1. Exact code
            cur.execute("SELECT * FROM ce_consents WHERE consent_code = ?", (loc,))
            r = cur.fetchone()
            if r:
                return dict(r)

            # 2. Exact DNI or DNI with prefix stripped
            dni_cand = loc.upper().replace("DNI-", "").replace("DNI", "").strip()
            cur.execute("SELECT * FROM ce_consents WHERE data_subject_id = ? OR data_subject_id = ?", (loc, dni_cand))
            r = cur.fetchone()
            if r:
                return dict(r)

            # 3. Fuzzy search across all records
            cur.execute("SELECT * FROM ce_consents")
            rows = [dict(row) for row in cur.fetchall()]
            for row in rows:
                name_norm = norm(row.get("data_subject_name") or "")
                # Substring check
                if loc_norm in name_norm or any(part in name_norm for part in loc_norm.split() if len(part) >= 4):
                    return row

            # 4. By notice version
            for row in rows:
                if loc.lower() in str(row.get("privacy_notice_version") or "").lower():
                    return row

        return None

    def resolve_person_fuzzy(self, locator: str, threshold: float = 0.50) -> List[Dict[str, Any]]:
        """
        Fuzzy matches a person's name or DNI against ce_consents.
        Returns a list of candidate dicts sorted by similarity score.
        Supports typos (e.g. 'aleria' for 'Valeria'), partial tokens, and token reordering.
        """
        from difflib import SequenceMatcher
        loc = locator.strip()
        loc_norm = norm(loc)
        tokens_loc = set(t for t in loc_norm.split() if len(t) >= 3)

        with self._get_connection() as conn:
            cur = conn.cursor()
            cur.execute("SELECT * FROM ce_consents")
            all_rows = [dict(r) for r in cur.fetchall()]

        candidates = []
        seen_subjects = set()

        for row in all_rows:
            subj_id = row.get("data_subject_id")
            name = row.get("data_subject_name") or ""
            name_norm = norm(name)

            if subj_id in seen_subjects:
                continue

            # Direct DNI match
            if loc == subj_id or (subj_id and loc in subj_id):
                candidates.append({"score": 1.0, "match_type": "dni_exact", "record": row})
                seen_subjects.add(subj_id)
                continue

            # Direct exact or substring match on name
            if loc_norm == name_norm:
                candidates.append({"score": 1.0, "match_type": "name_exact", "record": row})
                seen_subjects.add(subj_id)
                continue
            if loc_norm in name_norm:
                candidates.append({"score": 0.95, "match_type": "name_substring", "record": row})
                seen_subjects.add(subj_id)
                continue

            # Token overlap & fuzzy sequence matching
            tokens_name = set(t for t in name_norm.split() if len(t) >= 3)
            overlap = tokens_loc.intersection(tokens_name)
            token_ratio = len(overlap) / max(len(tokens_loc), 1)

            # Sequence matcher on full string and token pairs
            seq_score = SequenceMatcher(None, loc_norm, name_norm).ratio()

            # Word-level fuzzy similarity (e.g. 'aleria' vs 'valeria' -> 0.92)
            word_scores = []
            for t_loc in loc_norm.split():
                if len(t_loc) >= 3:
                    best_w = max((SequenceMatcher(None, t_loc, t_name).ratio() for t_name in name_norm.split()), default=0.0)
                    word_scores.append(best_w)
            avg_word_score = sum(word_scores) / len(word_scores) if word_scores else 0.0

            final_score = max(seq_score, token_ratio * 0.9, avg_word_score)

            if final_score >= threshold:
                candidates.append({
                    "score": round(final_score, 2),
                    "match_type": "fuzzy",
                    "record": row
                })
                seen_subjects.add(subj_id)

        candidates.sort(key=lambda x: x["score"], reverse=True)
        return candidates

    def resolve_document_fuzzy(self, locator: str) -> Optional[Dict[str, Any]]:
        """
        Resolves a privacy notice or document by code or keywords.
        """
        loc = locator.strip().upper()
        loc_clean = loc.replace(" ", "-")

        with self._get_connection() as conn:
            cur = conn.cursor()
            # 1. Exact match in ce_documents or ce_consents
            cur.execute("SELECT * FROM ce_documents WHERE UPPER(code) = ? OR UPPER(code) = ?", (loc, loc_clean))
            d = cur.fetchone()
            if d:
                return dict(d)

            # 2. Check privacy notice version in ce_consents
            cur.execute("SELECT * FROM ce_consents WHERE UPPER(privacy_notice_version) = ? LIMIT 1", (loc,))
            c = cur.fetchone()
            if c:
                return {
                    "code": c["privacy_notice_version"],
                    "process_code": c.get("purpose_category"),
                    "title": f"Aviso de Privacidad {c['privacy_notice_version']}",
                    "purpose": c.get("purpose"),
                    "source": "ce_consents"
                }

            # 3. Substring search in notice version or title
            cur.execute("SELECT * FROM ce_consents WHERE UPPER(privacy_notice_version) LIKE ? LIMIT 1", (f"%{loc}%",))
            c = cur.fetchone()
            if c:
                return {
                    "code": c["privacy_notice_version"],
                    "process_code": c.get("purpose_category"),
                    "title": f"Aviso de Privacidad {c['privacy_notice_version']}",
                    "purpose": c.get("purpose"),
                    "source": "ce_consents"
                }

            # 4. Keyword heuristic
            for kw, code in [
                ("BIEN", "POL-UNSA-BIEN-v2.0"),
                ("COMEDOR", "POL-UNSA-BIEN-v2.0"),
                ("EMPLEO", "AVISO-EMPLEO-v1.3"),
                ("BOLSA", "AVISO-EMPLEO-v1.3"),
                ("BIBLIO", "POL-BIBLIO-UNSA-v3.1"),
                ("MATRI", "AVISO-MATRICULA-v1.0"),
            ]:
                if kw in loc:
                    return {
                        "code": code,
                        "title": f"Aviso {code}",
                        "source": "keyword_heuristic"
                    }

        return None

    def search_consents(
        self,
        query: Optional[str] = None,
        dni: Optional[str] = None,
        code: Optional[str] = None,
        status: Optional[str] = None,
        notice_version: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        self._pull_from_postgres_if_available()
        with self._get_connection() as conn:
            cur = conn.cursor()
            sql = "SELECT * FROM ce_consents WHERE 1=1"
            params = []

            if dni:
                import re
                clean_dni = re.sub(r"[^\d]", "", dni)
                if clean_dni and clean_dni != dni:
                    sql += " AND (data_subject_id LIKE ? OR data_subject_id LIKE ?)"
                    params.extend([f"%{dni}%", f"%{clean_dni}%"])
                else:
                    sql += " AND data_subject_id LIKE ?"
                    params.append(f"%{dni}%")
            if code:
                sql += " AND consent_code LIKE ?"
                params.append(f"%{code}%")
            if status:
                sql += " AND status = ?"
                params.append(status.upper())
            if notice_version:
                sql += " AND privacy_notice_version LIKE ?"
                params.append(f"%{notice_version}%")
            if query:
                sql += " AND (data_subject_name LIKE ? OR purpose LIKE ? OR consent_code LIKE ? OR data_subject_id LIKE ?)"
                q_wild = f"%{query}%"
                params.extend([q_wild, q_wild, q_wild, q_wild])

            sql += " ORDER BY consent_code ASC, granted_at DESC LIMIT 100"
            cur.execute(sql, params)
            return [dict(r) for r in cur.fetchall()]

    def get_all_consents(self) -> List[Dict[str, Any]]:
        self._pull_from_postgres_if_available()
        with self._get_connection() as conn:
            cur = conn.cursor()
            cur.execute("SELECT * FROM ce_consents ORDER BY consent_code ASC")
            return [dict(r) for r in cur.fetchall()]

    def get_all_documents(self) -> List[Dict[str, Any]]:
        self._pull_from_postgres_if_available()
        with self._get_connection() as conn:
            cur = conn.cursor()
            cur.execute("SELECT * FROM ce_documents ORDER BY code ASC")
            return [dict(r) for r in cur.fetchall()]

    def get_all_processes(self) -> List[Dict[str, Any]]:
        self._pull_from_postgres_if_available()
        with self._get_connection() as conn:
            cur = conn.cursor()
            cur.execute("SELECT * FROM ce_processes ORDER BY code ASC")
            return [dict(r) for r in cur.fetchall()]

    def get_all_assets(self) -> List[Dict[str, Any]]:
        with self._get_connection() as conn:
            cur = conn.cursor()
            cur.execute("SELECT * FROM ce_assets ORDER BY id ASC")
            return [dict(r) for r in cur.fetchall()]

    def get_consent_history(self, consent_code: str) -> List[Dict[str, Any]]:
        with self._get_connection() as conn:
            cur = conn.cursor()
            cur.execute("SELECT * FROM ce_consent_history WHERE consent_code = ? ORDER BY id ASC", (consent_code,))
            return [dict(r) for r in cur.fetchall()]

    def get_recent_history(self, limit: int = 20) -> List[Dict[str, Any]]:
        with self._get_connection() as conn:
            cur = conn.cursor()
            cur.execute("SELECT * FROM ce_consent_history ORDER BY id DESC LIMIT ?", (limit,))
            return [dict(r) for r in cur.fetchall()]

    def add_history_entry(self, consent_code: str, action: str, actor: str = "sistema", details: Optional[str] = None) -> None:
        with self._get_connection() as conn:
            cur = conn.cursor()
            cur.execute(
                "INSERT INTO ce_consent_history (consent_code, action, actor, details, timestamp) VALUES (?, ?, ?, ?, CURRENT_TIMESTAMP)",
                (consent_code, action, actor, details)
            )
            conn.commit()

    def search_doc_fragments(self, query: str, doc_code: Optional[str] = None) -> List[Dict[str, Any]]:
        """Instant FTS5 text search (< 5 ms)."""
        clean_q = strip_accents(query).replace("'", "").replace('"', "")
        terms = [t for t in clean_q.split() if len(t) > 2]
        if not terms:
            return []
        match_query = " AND ".join(terms)
        with self._get_connection() as conn:
            cur = conn.cursor()
            try:
                if doc_code:
                    sql = """
                    SELECT doc_code, section_title, fragment_text, rank
                    FROM ce_doc_fragments_fts
                    WHERE ce_doc_fragments_fts MATCH ? AND doc_code = ?
                    ORDER BY rank LIMIT 10
                    """
                    cur.execute(sql, (match_query, doc_code))
                else:
                    sql = """
                    SELECT doc_code, section_title, fragment_text, rank
                    FROM ce_doc_fragments_fts
                    WHERE ce_doc_fragments_fts MATCH ?
                    ORDER BY rank LIMIT 10
                    """
                    cur.execute(sql, (match_query,))
                return [dict(r) for r in cur.fetchall()]
            except Exception as e:
                logger.warning("FTS5 match failed (%s), falling back to LIKE query.", e)
                like_term = f"%{terms[0]}%"
                if doc_code:
                    cur.execute("SELECT * FROM ce_doc_fragments WHERE fragment_text LIKE ? AND doc_code = ? LIMIT 5", (like_term, doc_code))
                else:
                    cur.execute("SELECT * FROM ce_doc_fragments WHERE fragment_text LIKE ? LIMIT 5", (like_term,))
                return [dict(r) for r in cur.fetchall()]

    def record_finding(self, run_id: str, target_code: str, rule_id: str, severity: str, message: str, details: Optional[Dict[str, Any]] = None) -> None:
        with self._get_connection() as conn:
            cur = conn.cursor()
            cur.execute("""
            INSERT INTO ce_findings (run_id, target_code, rule_id, severity, message, details_json)
            VALUES (?, ?, ?, ?, ?, ?)
            """, (run_id, target_code, rule_id, severity, message, json.dumps(details or {}, ensure_ascii=False)))
            conn.commit()

    def get_findings(self, run_id: Optional[str] = None) -> List[Dict[str, Any]]:
        with self._get_connection() as conn:
            cur = conn.cursor()
            if run_id:
                cur.execute("SELECT * FROM ce_findings WHERE run_id = ? ORDER BY id DESC", (run_id,))
            else:
                cur.execute("SELECT * FROM ce_findings ORDER BY id DESC LIMIT 500")
            return [dict(r) for r in cur.fetchall()]

    def get_setting(self, key: str, default: Optional[str] = None) -> Optional[str]:
        with self._get_connection() as conn:
            cur = conn.cursor()
            cur.execute("SELECT value FROM ce_settings WHERE key = ?", (key,))
            row = cur.fetchone()
            return row["value"] if row else default

    def set_setting(self, key: str, value: str) -> None:
        with self._get_connection() as conn:
            cur = conn.cursor()
            cur.execute("""
            INSERT INTO ce_settings (key, value) VALUES (?, ?)
            ON CONFLICT(key) DO UPDATE SET value = excluded.value, updated_at = CURRENT_TIMESTAMP
            """, (key, value))
            conn.commit()

    def upsert_rag_doc(
        self,
        namespace: str,
        doc_code: str,
        title: str,
        content: str,
        is_blank_template: bool = False,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> None:
        allowed = {"ns:normativa_plantillas", "ns:evidencia_institucional", "ns:instancias_borrador"}
        if namespace not in allowed:
            raise ValueError(f"Namespace RAG inválido: {namespace}")
        with self._get_connection() as conn:
            cur = conn.cursor()
            cur.execute(
                """
                INSERT INTO ce_rag_docs (namespace, doc_code, title, content, is_blank_template, metadata_json)
                VALUES (?, ?, ?, ?, ?, ?)
                ON CONFLICT(namespace, doc_code) DO UPDATE SET
                    title = excluded.title,
                    content = excluded.content,
                    is_blank_template = excluded.is_blank_template,
                    metadata_json = excluded.metadata_json
                """,
                (namespace, doc_code, title, content, 1 if is_blank_template else 0, json.dumps(metadata or {}, ensure_ascii=False)),
            )
            conn.commit()

    def search_rag_namespace(
        self,
        query: str,
        namespace: str = "ns:evidencia_institucional",
        limit: int = 5,
    ) -> List[Dict[str, Any]]:
        allowed = {"ns:normativa_plantillas", "ns:evidencia_institucional", "ns:instancias_borrador"}
        if namespace not in allowed:
            raise ValueError(f"Namespace RAG inválido: {namespace}")
        terms = [t for t in strip_accents(query or "").lower().split() if len(t) > 2]
        with self._get_connection() as conn:
            cur = conn.cursor()
            cur.execute(
                "SELECT namespace, doc_code, title, content, is_blank_template, metadata_json FROM ce_rag_docs WHERE namespace = ?",
                (namespace,),
            )
            rows = [dict(r) for r in cur.fetchall()]
        if not terms:
            return rows[:limit]
        scored = []
        for r in rows:
            hay = strip_accents(f"{r.get('title', '')} {r.get('content', '')}").lower()
            score = sum(1 for t in terms if t in hay)
            if score > 0:
                r["match_score"] = score
                scored.append(r)
        scored.sort(key=lambda x: x["match_score"], reverse=True)
        return scored[:limit]

    def seed_pims_rag_namespaces(self, templates_root: str, unsa_dir: str) -> Dict[str, int]:
        """Populates ns:normativa_plantillas (39 blank templates) and ns:instancias_borrador (pims-unsa) with strict isolation."""
        counts = {"ns:normativa_plantillas": 0, "ns:instancias_borrador": 0}
        try:
            from ..pims_engine import load_manifest
            manifest = load_manifest(templates_root)
            for t in manifest.get("templates", []):
                order_idx = t.get("id") or t.get("order_index")
                folder_grp = t.get("folder_group") or t.get("folder")
                ftype = t.get("file_format") or t.get("file_type")
                rscope = t.get("pims_role") or t.get("role_scope")
                self.upsert_rag_doc(
                    namespace="ns:normativa_plantillas",
                    doc_code=t["slug"],
                    title=t.get("title", t["slug"]),
                    content=f"Plantilla #{order_idx} {t.get('title')} ({folder_grp}) ISO/IEC 27701:2025",
                    is_blank_template=True,
                    metadata={"file_type": ftype, "role_scope": rscope},
                )
                counts["ns:normativa_plantillas"] += 1
        except Exception:
            pass
        if os.path.isdir(unsa_dir):
            for fname in sorted(os.listdir(unsa_dir)):
                if fname.endswith((".docx", ".xlsx")) and not fname.startswith("~$"):
                    stem = os.path.splitext(fname)[0]
                    self.upsert_rag_doc(
                        namespace="ns:instancias_borrador",
                        doc_code=f"UNSA-{stem[:48]}",
                        title=stem.replace("_", " "),
                        content=f"Instancia UNSA en revisión ('R'): {fname}",
                        is_blank_template=False,
                        metadata={"status": "R", "filename": fname},
                    )
                    counts["ns:instancias_borrador"] += 1
        return counts

