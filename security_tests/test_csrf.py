from test_access_control import baseline_app


def test_session_cookie_httponly(baseline_app):
    assert baseline_app.app.config[
        "SESSION_COOKIE_HTTPONLY"
    ] is True


def test_session_cookie_samesite(baseline_app):
    assert baseline_app.app.config[
        "SESSION_COOKIE_SAMESITE"
    ] in ("Lax", "Strict")


def test_session_cookie_secure(baseline_app):
    assert baseline_app.app.config[
        "SESSION_COOKIE_SECURE"
    ] is True


def test_delete_uses_safe_http_method(baseline_app):
    rules = baseline_app.app.url_map.iter_rules()

    for rule in rules:
        if rule.rule.startswith("/notes/delete/"):
            assert "GET" not in rule.methods
            assert "POST" in rule.methods or \
                   "DELETE" in rule.methods
            return

    raise AssertionError("Delete endpoint not found")


def test_logout_uses_post(baseline_app):
    for rule in baseline_app.app.url_map.iter_rules():
        if rule.rule == "/logout":
            assert "GET" not in rule.methods
            assert "POST" in rule.methods
            return

    raise AssertionError("Logout endpoint not found")