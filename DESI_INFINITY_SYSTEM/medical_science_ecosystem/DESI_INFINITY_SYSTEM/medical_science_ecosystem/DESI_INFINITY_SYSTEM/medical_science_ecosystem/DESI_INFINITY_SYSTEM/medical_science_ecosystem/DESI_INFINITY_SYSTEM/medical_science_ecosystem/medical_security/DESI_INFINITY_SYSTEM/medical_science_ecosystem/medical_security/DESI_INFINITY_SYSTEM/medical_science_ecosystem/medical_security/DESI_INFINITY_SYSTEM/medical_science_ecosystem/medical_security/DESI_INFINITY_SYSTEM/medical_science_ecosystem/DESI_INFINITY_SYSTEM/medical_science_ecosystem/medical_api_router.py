from fastapi import APIRouter
from pydantic import BaseModel
from DESI_INFINITY_SYSTEM.medical_science_ecosystem.medical_master_controller import MedicalMasterController

router = APIRouter(prefix="/desi/v6.2.0/medical", tags=["DESI∞ ATLAS Medical Ecosystem"])
controller = MedicalMasterController()


class DispatchRequest(BaseModel):
    role: str
    capability: str
    domain: str
    action: str
    evidence_tier: str = "educational_simulation_only"
    citations: list[str] = []
    has_consent: bool = True


@router.get("/manifest")
def get_manifest() -> dict[str, object]:
    return controller.registry.manifest()


@router.post("/dispatch")
def dispatch_request(req: DispatchRequest) -> dict[str, object]:
    return controller.dispatch(
        role=req.role,
        capability=req.capability,
        domain=req.domain,
        action=req.action,
        evidence_tier=req.evidence_tier,
        citations=req.citations,
        has_consent=req.has_consent,
    )
