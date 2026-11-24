"""REST backend adapter against a live GESTITEL API server."""

import os
from typing import Any, Dict, List, Optional

import httpx

from .base import ConsentBackend


class GestitelRestBackend(ConsentBackend):
    def __init__(self, base_url: Optional[str] = None, timeout: float = 10.0):
        self.base_url = (base_url or os.getenv("GESTITEL_API_URL", "http://localhost:8000")).rstrip("/")
        self.timeout = timeout

    def upsert_document(self, doc: Dict[str, Any]) -> None:
        with httpx.Client(timeout=self.timeout) as client:
            client.post(f"{self.base_url}/api/documents/", json=doc)

    def upsert_process(self, proc: Dict[str, Any]) -> None:
        with httpx.Client(timeout=self.timeout) as client:
            client.post(f"{self.base_url}/api/processes/", json=proc)

    def upsert_asset(self, asset: Dict[str, Any]) -> None:
        with httpx.Client(timeout=self.timeout) as client:
            client.post(f"{self.base_url}/api/assets/", json=asset)

    def upsert_consent(self, consent: Dict[str, Any]) -> Dict[str, Any]:
        with httpx.Client(timeout=self.timeout) as client:
            res = client.post(f"{self.base_url}/api/consents/", json=consent)
            return res.json()

    def get_consent_by_code(self, code: str) -> Optional[Dict[str, Any]]:
        with httpx.Client(timeout=self.timeout) as client:
            res = client.get(f"{self.base_url}/api/consents/?code={code}")
            items = res.json()
            return items[0] if items else None

    def search_consents(self, query: Optional[str] = None, dni: Optional[str] = None, code: Optional[str] = None, status: Optional[str] = None, notice_version: Optional[str] = None) -> List[Dict[str, Any]]:
        params = {}
        if dni: params["dni"] = dni
        if code: params["code"] = code
        if status: params["status"] = status
        with httpx.Client(timeout=self.timeout) as client:
            res = client.get(f"{self.base_url}/api/consents/", params=params)
            return res.json()

    def get_all_consents(self) -> List[Dict[str, Any]]:
        with httpx.Client(timeout=self.timeout) as client:
            return client.get(f"{self.base_url}/api/consents/").json()

    def get_all_documents(self) -> List[Dict[str, Any]]:
        with httpx.Client(timeout=self.timeout) as client:
            return client.get(f"{self.base_url}/api/documents/").json()

    def get_all_processes(self) -> List[Dict[str, Any]]:
        with httpx.Client(timeout=self.timeout) as client:
            return client.get(f"{self.base_url}/api/processes/").json()

    def get_consent_history(self, consent_code: str) -> List[Dict[str, Any]]:
        return []

    def add_history_entry(self, consent_code: str, action: str, actor: str = "sistema", details: Optional[str] = None) -> None:
        pass

