class CaseStudyRunner:
    def __init__(self):
        self.system_name = "DESI∞ INFINITY SYSTEM"
        self.intelligence = "ATLAS Medical Intelligence"
        self.version = "V6.2.0"
        self.cases: dict[str, dict[str, object]] = {}

    def create_case(self, case_id: str, title: str, prompts: list[str]) -> dict[str, object]:
        record = {
            "case_id": case_id,
            "system": self.system_name,
            "intelligence": self.intelligence,
            "version": self.version,
            "title": title,
            "prompts": prompts,
            "mode": "educational_case_study_only",
            "clinical_authorization": False,
            "responses": [],
        }
        self.cases[case_id] = record
        return record

    def submit_response(self, case_id: str, learner: str, answer: str) -> dict[str, object]:
        case = self.cases.get(case_id)
        if not case:
            return {"version": self.version, "found": False, "case_id": case_id}
        responses = list(case["responses"])
        responses.append({"learner": learner, "answer": answer})
        case["responses"] = responses
        return case
