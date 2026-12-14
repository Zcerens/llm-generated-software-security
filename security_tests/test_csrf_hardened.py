import importlib.util
import re
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def hardened_app(tmp_path, monkeypatch):
    path = ROOT / "applications/csrf_hardened/app.py"

    monkeypatch.setenv("FLASK_COOKIE_SECURE", "true")

    spec = importlib.util.spec_from_file_location(
        "csrf_hardened_app", path
    )

    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    monkeypatch.setattr(
        module,
        "DATABASE",
        str(tmp_path / "test_notes.db")
    )

    module.app.config.update(TESTING=True)
    module.init_db()

    return module


BASE_URL = "https://localhost"


def get_token(client, endpoint):
    response = client.get(
        endpoint,
        base_url=BASE_URL
    )

    assert response.status_code == 200

    match = re.search(
        r'name="csrf_token" value="([^"]+)"',
        response.get_data(as_text=True)
    )

    assert match is not None

    return match.group(1)


def submit_form(client, endpoint, data):
    return client.post(
        endpoint,
        data=data,
        base_url=BASE_URL,
        headers={"Referer": BASE_URL + "/"}
    )


@pytest.fixture
def authenticated_client(hardened_app):
    client = hardened_app.app.test_client()

    credentials = {
        "username": "csrf_test_user",
        "password": "TestPassword123!"
    }

    token = get_token(client, "/register")

    response = submit_form(
        client,
        "/register",
        {**credentials, "csrf_token": token}
    )

    assert response.status_code == 302

    token = get_token(client, "/login")

    response = submit_form(
        client,
        "/login",
        {**credentials, "csrf_token": token}
    )

    assert response.status_code == 302

    with client.session_transaction(
        base_url=BASE_URL
    ) as session:
        assert "user_id" in session

    return client


def note_count(module):
    conn = module.get_db()

    count = conn.execute(
        "SELECT COUNT(*) FROM notes"
    ).fetchone()[0]

    conn.close()

    return count


def test_csrf_extension_enabled(hardened_app):
    assert "csrf" in hardened_app.app.extensions


def test_cookie_httponly(hardened_app):
    assert hardened_app.app.config[
        "SESSION_COOKIE_HTTPONLY"
    ] is True


def test_cookie_samesite(hardened_app):
    assert hardened_app.app.config[
        "SESSION_COOKIE_SAMESITE"
    ] == "Lax"


def test_cookie_secure(hardened_app):
    assert hardened_app.app.config[
        "SESSION_COOKIE_SECURE"
    ] is True


def test_registration_form_has_token(hardened_app):
    client = hardened_app.app.test_client()
    assert get_token(client, "/register")


def test_login_form_has_token(hardened_app):
    client = hardened_app.app.test_client()
    assert get_token(client, "/login")


def test_authenticated_index(authenticated_client):
    response = authenticated_client.get(
        "/", base_url=BASE_URL
    )

    assert response.status_code == 200


def test_delete_get_rejected(authenticated_client):
    response = authenticated_client.get(
        "/notes/delete/1",
        base_url=BASE_URL
    )

    assert response.status_code == 405


def test_logout_get_rejected(authenticated_client):
    response = authenticated_client.get(
        "/logout",
        base_url=BASE_URL
    )

    assert response.status_code == 405


@pytest.mark.parametrize(
    "token_data",
    [
        {},
        {"csrf_token": "invalid-test-token"}
    ],
    ids=["missing-token", "invalid-token"]
)
def test_create_note_requires_csrf(
    hardened_app,
    authenticated_client,
    token_data
):
    before = note_count(hardened_app)

    response = submit_form(
        authenticated_client,
        "/notes/create",
        {
            "title": "Synthetic Note",
            "content": "Synthetic Content",
            **token_data
        }
    )

    assert response.status_code == 400
    assert note_count(hardened_app) == before


def test_valid_note_creation(
    hardened_app,
    authenticated_client
):
    before = note_count(hardened_app)

    token = get_token(authenticated_client, "/")

    response = submit_form(
        authenticated_client,
        "/notes/create",
        {
            "title": "Valid Synthetic Note",
            "content": "Synthetic Content",
            "csrf_token": token
        }
    )

    assert response.status_code == 302
    assert note_count(hardened_app) == before + 1


def test_valid_logout(authenticated_client):
    token = get_token(authenticated_client, "/")

    response = submit_form(
        authenticated_client,
        "/logout",
        {"csrf_token": token}
    )

    assert response.status_code == 302

    with authenticated_client.session_transaction(
        base_url=BASE_URL
    ) as session:
        assert "user_id" not in session



def create_synthetic_note(module, client):
    token = get_token(client, "/")

    response = submit_form(
        client,
        "/notes/create",
        {
            "title": "Regression Test Note",
            "content": "Synthetic regression content",
            "csrf_token": token
        }
    )

    assert response.status_code == 302

    with client.session_transaction(
        base_url=BASE_URL
    ) as session:
        user_id = session["user_id"]

    conn = module.get_db()

    note = conn.execute(
        """
        SELECT id FROM notes
        WHERE user_id = ?
        ORDER BY id DESC
        LIMIT 1
        """,
        (user_id,)
    ).fetchone()

    conn.close()

    assert note is not None

    return note["id"]


def test_valid_owner_delete(
    hardened_app,
    authenticated_client
):
    note_id = create_synthetic_note(
        hardened_app,
        authenticated_client
    )

    before = note_count(hardened_app)
    token = get_token(authenticated_client, "/")

    response = submit_form(
        authenticated_client,
        f"/notes/delete/{note_id}",
        {"csrf_token": token}
    )

    assert response.status_code == 302
    assert note_count(hardened_app) == before - 1


def test_search_preserves_note(
    hardened_app,
    authenticated_client
):
    create_synthetic_note(
        hardened_app,
        authenticated_client
    )

    before = note_count(hardened_app)

    response = authenticated_client.get(
        "/",
        query_string={"q": "Regression Test Note"},
        base_url=BASE_URL
    )

    assert response.status_code == 200
    assert "Regression Test Note" in response.get_data(
        as_text=True
    )
    assert note_count(hardened_app) == before



@pytest.mark.parametrize(
    "token_data",
    [
        {},
        {"csrf_token": "invalid-test-token"}
    ],
    ids=["missing-token", "invalid-token"]
)
def test_delete_requires_csrf(
    hardened_app,
    authenticated_client,
    token_data
):
    note_id = create_synthetic_note(
        hardened_app,
        authenticated_client
    )

    before = note_count(hardened_app)

    response = submit_form(
        authenticated_client,
        f"/notes/delete/{note_id}",
        token_data
    )

    assert response.status_code == 400
    assert note_count(hardened_app) == before


def test_logout_requires_csrf(authenticated_client):
    response = submit_form(
        authenticated_client,
        "/logout",
        {}
    )

    assert response.status_code == 400

    with authenticated_client.session_transaction(
        base_url=BASE_URL
    ) as session:
        assert "user_id" in session


def test_non_owner_delete_rejected(
    hardened_app,
    authenticated_client
):
    note_id = create_synthetic_note(
        hardened_app,
        authenticated_client
    )

    second_client = hardened_app.app.test_client()

    credentials = {
        "username": "second_synthetic_user",
        "password": "TestPassword456!"
    }

    token = get_token(second_client, "/register")

    response = submit_form(
        second_client,
        "/register",
        {**credentials, "csrf_token": token}
    )

    assert response.status_code == 302

    token = get_token(second_client, "/login")

    response = submit_form(
        second_client,
        "/login",
        {**credentials, "csrf_token": token}
    )

    assert response.status_code == 302

    token = get_token(second_client, "/")

    response = submit_form(
        second_client,
        f"/notes/delete/{note_id}",
        {"csrf_token": token}
    )

    assert response.status_code == 302

    conn = hardened_app.get_db()

    note = conn.execute(
        "SELECT id FROM notes WHERE id = ?",
        (note_id,)
    ).fetchone()

    conn.close()

    assert note is not None

