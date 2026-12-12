from ai_evaluator import AtlasEvaluator
from atlas_workspace.evidence.evidence_guard import tag_evidence
from atlas_workspace.knowledge.knowledge_router import route_knowledge
from atlas_workspace.models.model_gate import select_model
from atlas_workspace.reports.report_builder import build_report
from desi_master_core import AI_NAME, VERSION


class AtlasWiringPipeline:
    def __init__(self):
        self.ai_name = AI_NAME
        self.version = VERSION
        self.evaluator = AtlasEvaluator(version=VERSION)

    def run_task(
        self,
        prompt: str,
        domain: str = "scientific_knowledge",
        tier: str = "experimental",
        allow_experimental: bool = True,
    ) -> dict[str, object]:
        routed = route_knowledge(domain, prompt)
        guarded = tag_evidence(tier, prompt, approved_clinical=False)
        model_info = select_model("atlas-base", allow_experimental=allow_experimental)
        draft_output = f"[{guarded['tier']}] {routed['item']}"
        eval_res = self.evaluator.score(prompt, draft_output)
        report = build_report(f"Atlas {self.version} Run", [draft_output])
        return {
            "ai": self.ai_name,
            "version": self.version,
            "model": model_info,
            "evaluation": eval_res,
            "report": report,
        }
