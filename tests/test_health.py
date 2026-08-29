from calculator import health_check


def test_health():
    assert health_check() == "healthy"
