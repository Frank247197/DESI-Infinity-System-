"""AI model catalogue.

Track model cards, weights, runtime requirements, safety notes and license terms.
"""
from ..models import ResourceRecord

KIND = "ai_models"
def select(records: list[ResourceRecord]) -> list[ResourceRecord]:
    return [record for record in records if record.kind in {
        "ai_model"
    }]
