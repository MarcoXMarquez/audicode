"""
rag_manager.py

A thin wrapper around VectorRAG for backward compatibility and additional features.
"""

import logging
from typing import List, Dict, Any, Optional

from audicode.core.constants import CHROMA_DIR

# Try to import from different possible locations
try:
    from rag_vector import VectorRAG
except ImportError:
    try:
        from .rag_vector import VectorRAG
    except ImportError:
        from audicode.features.rag.rag_vector import VectorRAG

logger = logging.getLogger(__name__)

NS_NORMATIVA_PLANTILLAS = "ns:normativa_plantillas"
NS_EVIDENCIA_INSTITUCIONAL = "ns:evidencia_institucional"
NS_INSTANCIAS_BORRADOR = "ns:instancias_borrador"
ALLOWED_RAG_NAMESPACES = {
    NS_NORMATIVA_PLANTILLAS,
    NS_EVIDENCIA_INSTITUCIONAL,
    NS_INSTANCIAS_BORRADOR,
}

class RAGManager:
    """
    A manager class that wraps VectorRAG for backward compatibility.
    Most methods delegate directly to VectorRAG.
    """
    
    def __init__(self, persist_directory: str = CHROMA_DIR):
        """Initialize the RAGManager with VectorRAG."""
        self.vector_rag = VectorRAG(persist_directory=persist_directory)
        logger.info("RAGManager initialized as wrapper for VectorRAG")
    
    # Delegate all methods to VectorRAG
    def search(self, query: str, k: int = 5, owner: Optional[str] = None) -> List[Dict[str, Any]]:
        """Search for documents - delegates to VectorRAG."""
        return self.vector_rag.search(query, k, owner=owner)
    
    def index_personal_documents(
        self,
        directory: str,
        file_extensions: Optional[set] = None,
        owner: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Index documents - delegates to VectorRAG."""
        return self.vector_rag.index_personal_documents(
            directory,
            file_extensions=file_extensions,
            owner=owner,
        )
    
    def retrieve(self, query: str, k: int = 5) -> List[str]:
        """Retrieve relevant chunks - delegates to VectorRAG."""
        return self.vector_rag.retrieve(query, k)
    
    def rebuild_index(self) -> bool:
        """Rebuild index - delegates to VectorRAG."""
        return self.vector_rag.rebuild_index()
    
    def get_stats(self) -> Dict[str, Any]:
        """Get stats - delegates to VectorRAG."""
        return self.vector_rag.get_stats()
    
    def add_document(self, text: str, metadata: Dict[str, Any]) -> bool:
        """Add single document - delegates to VectorRAG."""
        return self.vector_rag.add_document(text, metadata)
    
    def add_documents_batch(self, docs: List[tuple]) -> Dict[str, Any]:
        """Add documents in batch - delegates to VectorRAG."""
        return self.vector_rag.add_documents_batch(docs)

    def search_namespace(
        self,
        query: str,
        namespace: str = NS_EVIDENCIA_INSTITUCIONAL,
        k: int = 5,
        owner: Optional[str] = None,
    ) -> List[Dict[str, Any]]:
        """Searches RAG results strictly filtered to the requested namespace."""
        if namespace not in ALLOWED_RAG_NAMESPACES:
            raise ValueError(f"Namespace RAG no permitido: {namespace}")
        raw = self.search(query, k=max(k * 3, 15), owner=owner)
        filtered = [
            r for r in raw
            if (r.get("metadata") or {}).get("namespace", NS_EVIDENCIA_INSTITUCIONAL) == namespace
        ]
        return filtered[:k]
