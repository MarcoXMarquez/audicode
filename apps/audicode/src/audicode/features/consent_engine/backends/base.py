"""Abstract backend interface and default database path for Consent Engine."""

from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional

from audicode.core.constants import APP_DB as DEFAULT_DB_PATH


class ConsentBackend(ABC):
    @abstractmethod
    def upsert_document(self, doc: Dict[str, Any]) -> None: pass
    @abstractmethod
    def upsert_process(self, proc: Dict[str, Any]) -> None: pass
    @abstractmethod
    def upsert_asset(self, asset: Dict[str, Any]) -> None: pass
    @abstractmethod
    def upsert_consent(self, consent: Dict[str, Any]) -> Dict[str, Any]: pass
    @abstractmethod
    def get_consent_by_code(self, code: str) -> Optional[Dict[str, Any]]: pass
    @abstractmethod
    def search_consents(self, query: Optional[str] = None, dni: Optional[str] = None, code: Optional[str] = None, status: Optional[str] = None, notice_version: Optional[str] = None) -> List[Dict[str, Any]]: pass
    @abstractmethod
    def get_all_consents(self) -> List[Dict[str, Any]]: pass
    @abstractmethod
    def get_all_documents(self) -> List[Dict[str, Any]]: pass
    @abstractmethod
    def get_all_processes(self) -> List[Dict[str, Any]]: pass
    @abstractmethod
    def get_consent_history(self, consent_code: str) -> List[Dict[str, Any]]: pass
    def get_recent_history(self, limit: int = 20) -> List[Dict[str, Any]]: return []
    @abstractmethod
    def add_history_entry(self, consent_code: str, action: str, actor: str = "sistema", details: Optional[str] = None) -> None: pass
    def resolve_person_fuzzy(self, locator: str, threshold: float = 0.50) -> List[Dict[str, Any]]: return []
    def resolve_document_fuzzy(self, locator: str) -> Optional[Dict[str, Any]]: return None

