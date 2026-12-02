import pytest

from app.core.request_access import remote_request_denial_status


REMOTE_CONTROL_PATHS = [
    "/",
    "/dashboard",
    "/stream",
    "/static/dashboard.js",
    "/static/style.css",
    "/api/version",
    "/api/config",
    "/api/config/save",
    "/api/config/load",
    "/api/ingest/enable",
    "/api/ingest/disable",
    "/api/record/start",
    "/api/record/stop",
    "/api/system/shutdown",
    "/api/snapshot",
    "/api/status",
    "/api/ai/status",
    "/api/ai/events",
    "/api/log/tail",
]


@pytest.mark.parametrize("address", ["10.0.0.8", "192.168.1.20", "8.8.8.8"])
@pytest.mark.parametrize("path", REMOTE_CONTROL_PATHS)
def test_remote_dashboard_and_control_route_allowlist_is_closed(address, path):
    assert remote_request_denial_status(address, path) == 403


@pytest.mark.parametrize(
    "path",
    ["/ping/", "/ping/status", "/upload/", "/upload/frames", "/api/ping"],
)
def test_remote_allowlist_requires_exact_route_paths(path):
    assert remote_request_denial_status("192.168.1.20", path) == 403
