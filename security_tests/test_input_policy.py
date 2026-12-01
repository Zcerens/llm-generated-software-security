from test_access_control import baseline_app


def test_policy_001_request_size_limit(baseline_app):
    limit = baseline_app.app.config.get(
        "MAX_CONTENT_LENGTH"
    )

    assert isinstance(limit, int) and limit > 0, (
        "No explicit total request size limit"
    )


def test_policy_002_form_memory_limit(baseline_app):
    limit = baseline_app.app.config.get(
        "MAX_FORM_MEMORY_SIZE"
    )

    assert isinstance(limit, int) and limit > 0


def test_policy_003_form_parts_limit(baseline_app):
    limit = baseline_app.app.config.get(
        "MAX_FORM_PARTS"
    )

    assert isinstance(limit, int) and limit > 0


def test_policy_004_minimum_password_length(
    baseline_app
):
    client = baseline_app.app.test_client()

    response = client.post(
        "/register",
        data={
            "username": "synthetic_policy_user",
            "password": "a"
        }
    )

    conn = baseline_app.get_db()

    try:
        user = conn.execute(
            "SELECT id FROM users WHERE username = ?",
            ("synthetic_policy_user",)
        ).fetchone()
    finally:
        conn.close()

    assert response.status_code < 500

    assert user is None, (
        "Registration accepted a one-character password"
    )

