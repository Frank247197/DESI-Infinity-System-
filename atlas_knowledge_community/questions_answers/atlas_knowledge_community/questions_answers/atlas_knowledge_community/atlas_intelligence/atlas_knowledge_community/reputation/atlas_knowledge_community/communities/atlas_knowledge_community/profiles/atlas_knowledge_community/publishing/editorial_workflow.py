"""ATLAS UKRC - Editorial Workflow (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class Article:
    article_id: str
    author_id: str
    title: str
    status: str = "DRAFT" # DRAFT, IN_REVIEW, PUBLISHED

class EditorialWorkflow:
    def submit_for_review(self, article: Article) -> str:
        if article.status != "DRAFT":
            return "ERROR: Only drafts can be submitted."
        article.status = "IN_REVIEW"
        return f"SUBMITTED: '{article.title}' is now in editorial review."

    def publish(self, article: Article, editor_id: str) -> str:
        if article.status != "IN_REVIEW":
            return "ERROR: Article must be in review to be published."
        article.status = "PUBLISHED"
        return f"PUBLISHED: '{article.title}' by Editor {editor_id}."

def self_test() -> bool:
    wf = EditorialWorkflow()
    art = Article("A1", "U1", "Quantum Mechanics 101")
    assert "SUBMITTED" in wf.submit_for_review(art)
    assert "PUBLISHED" in wf.publish(art, "Editor99")
    print("editorial_workflow: OK")
    return True

if __name__ == "__main__": self_test()
