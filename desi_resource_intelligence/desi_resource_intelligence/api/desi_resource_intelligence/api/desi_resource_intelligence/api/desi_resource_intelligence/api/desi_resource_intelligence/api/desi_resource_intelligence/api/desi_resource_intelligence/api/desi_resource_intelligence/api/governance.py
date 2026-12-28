from ..policy import GovernancePolicy

class ResearchGovernance:
    """Enforces policy checks before research is returned to the user."""

    def __init__(self, policy: GovernancePolicy | None = None):
        self.policy = policy or GovernancePolicy()

    def approve(self, record) -> bool:
        try:
            self.policy.approve_for_use(record)
            return True
        except Exception:
            return False
