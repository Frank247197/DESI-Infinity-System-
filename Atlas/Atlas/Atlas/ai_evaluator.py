from desi_master_core import AI_NAME, VERSION


class AtlasEvaluator:
    def __init__(self, version: str = VERSION):
        self.ai_name = AI_NAME
        self.version = version

    def score(self, prompt: str, output: str) -> dict[str, object]:
        passed = bool(prompt.strip()) and bool(output.strip())
        return {
            "ai": self.ai_name,
            "version": self.version,
            "passed": passed,
            "length": len(output),
        }
