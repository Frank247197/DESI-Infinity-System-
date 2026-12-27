"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Evaluates simulated tissue staining metrics and artifact flags for research review.
"""

from dataclasses import dataclass
from typing import Dict, List


@dataclass(frozen=True)
class StainEvaluation:
    slide_id: str
    stain_type: str
    contrast_score: float
    artifacts: List[str]
    review_required: bool
    governance_boundary: str = "ClinicalSafetyBoundary: research/educational simulation only"


def evaluate_histology_stain(
    slide_id: str,
    stain_type: str,
    contrast_score: float,
    folding_detected: bool = False,
    bubble_detected: bool = False,
) -> StainEvaluation:
    artifacts: List[str] = []
    if folding_detected:
        artifacts.append("TISSUE_FOLD")
    if bubble_detected:
        artifacts.append("MOUNTING_BUBBLE")
    if contrast_score < 0.55:
        artifacts.append("LOW_CONTRAST")

    return StainEvaluation(
        slide_id=slide_id,
        stain_type=stain_type,
        contrast_score=round(max(0.0, min(1.0, contrast_score)), 4),
        artifacts=artifacts,
        review_required=bool(artifacts),
    )


def summarize_evaluation(evaluation: StainEvaluation) -> Dict[str, object]:
    return {
        "slide_id": evaluation.slide_id,
        "stain_type": evaluation.stain_type,
        "contrast_score": evaluation.contrast_score,
        "artifacts": list(evaluation.artifacts),
        "review_required": evaluation.review_required,
        "governance_boundary": evaluation.governance_boundary,
    }
