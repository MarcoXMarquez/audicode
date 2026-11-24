"""Domain repository exports for GESTITEL PostgreSQL tables."""

from .asset_repo import AssetRepo
from .consent_repo import ConsentRepo
from .document_repo import DocumentRepo
from .methodology_repo import AppraisalRangeRepo, EvaluationMatrixRepo
from .process_repo import ProcessRepo

__all__ = [
    "AppraisalRangeRepo",
    "AssetRepo",
    "ConsentRepo",
    "DocumentRepo",
    "EvaluationMatrixRepo",
    "ProcessRepo",
]
