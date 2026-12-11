from ai_evaluator import AtlasEvaluator


def test_evaluator_output():
    ev = AtlasEvaluator()
    out = ev.score("test prompt", "test response")
    assert out["passed"] is True
