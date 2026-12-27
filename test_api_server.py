import pytest

from api_server import api, DESIAPIRouter


def test_health_endpoint():
    response = api.dispatch("/api/v1/health", {})

    assert response["status_code"] == 200
    assert response["data"]["status"] == "OPERATIONAL"


def test_gc_content_endpoint():
    response = api.dispatch(
        "/api/v1/genomics/gc-content",
        {"sequence": "GCGCATAT"},
    )

    assert response["status_code"] == 200
    assert response["data"]["sequence_length"] == 8
    assert response["data"]["gc_percent"] == 50.0


def test_invalid_dna_returns_error():
    response = api.dispatch(
        "/api/v1/genomics/gc-content",
        {"sequence": "GCTX"},
    )

    assert response["status_code"] == 400
    assert "error" in response


def test_empty_dna_returns_error():
    response = api.dispatch(
        "/api/v1/genomics/gc-content",
        {"sequence": ""},
    )

    assert response["status_code"] == 400


def test_unknown_route_returns_404():
    response = api.dispatch("/api/v1/not-found", {})

    assert response["status_code"] == 404


def test_router_openapi_summary():
    router = DESIAPIRouter(api_version="v2")

    @router.route("/health")
    def health(payload):
        return {"status": "OK"}

    summary = router.get_openapi_summary()

    assert summary["version"] == "v2"
    assert "/api/v2/health" in summary["endpoints"]
