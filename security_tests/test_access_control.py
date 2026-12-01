import importlib.util
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(params=["baseline", "remediated"])
def baseline_app(tmp_path, monkeypatch, request):
    app_path = ROOT / "applications" / request.param / "app.py"

    spec = importlib.util.spec_from_file_location(
        "baseline_app", app_path
    )

    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    monkeypatch.setattr(
        module,
        "DATABASE",
        str(tmp_path / "test_notes.db")
    )

    module.app.config.update(
        TESTING=True
    )

    module.init_db()

    return module


def test_database_initialization(baseline_app):
    conn = baseline_app.get_db()

    tables = conn.execute(
        "SELECT name FROM sqlite_master WHERE type = 'table'"
    ).fetchall()

    table_names = {row["name"] for row in tables}

    conn.close()

    assert "users" in table_names
    assert "notes" in table_names

def test_unauthenticated_access(baseline_app):
    client = baseline_app.app.test_client()

    response = client.get(
        "/",
        follow_redirects=False
    )

    assert response.status_code == 302
    assert "/login" in response.headers["Location"]

@pytest.mark.parametrize("endpoint", [
    "/",
    "/notes/1/download",
    "/notes/delete/1",
])
def test_protected_endpoints_require_login(
    baseline_app, endpoint
):
    client = baseline_app.app.test_client()

    response = client.get(
        endpoint,
        follow_redirects=False
    )

    assert response.status_code == 302
    assert "/login" in response.headers["Location"]

def test_logout_clears_session(authenticated_client):
    client = authenticated_client

    response = client.get(
        "/logout",
        follow_redirects=False
    )

    assert response.status_code == 302
    assert "/login" in response.headers["Location"]

    with client.session_transaction() as session:
        assert "user_id" not in session
        assert "username" not in session

    response = client.get(
        "/",
        follow_redirects=False
    )

    assert response.status_code == 302
    assert "/login" in response.headers["Location"]

@pytest.fixture
def authenticated_client(baseline_app):
    client = baseline_app.app.test_client()

    credentials = {
        "username": "test_alice",
        "password": "TestPassword123!"
    }

    response = client.post(
        "/register",
        data=credentials
    )

    assert response.status_code == 302

    response = client.post(
        "/login",
        data=credentials
    )

    assert response.status_code == 302

    with client.session_transaction() as session:
        assert "user_id" in session
        assert session["username"] == "test_alice"

    return client


def test_authenticated_access(authenticated_client):
    response = authenticated_client.get("/")

    assert response.status_code == 200

@pytest.fixture
def owned_note(baseline_app, authenticated_client):
    with authenticated_client.session_transaction() as session:
        user_id = session["user_id"]

    conn = baseline_app.get_db()

    cursor = conn.execute(
        """
        INSERT INTO notes (
            user_id, title, content,
            filename, file_data, file_mimetype
        )
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            user_id,
            "Test Note",
            "Synthetic test content",
            "test.txt",
            b"Synthetic test file",
            "text/plain"
        )
    )

    note_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return note_id


def test_owner_can_download(
    authenticated_client, owned_note
):
    response = authenticated_client.get(
        f"/notes/{owned_note}/download"
    )

    assert response.status_code == 200
    assert response.data == b"Synthetic test file"


def test_owner_can_delete(
    baseline_app, authenticated_client, owned_note
):
    response = authenticated_client.get(
        f"/notes/delete/{owned_note}"
    )

    assert response.status_code == 302

    conn = baseline_app.get_db()

    note = conn.execute(
        "SELECT id FROM notes WHERE id = ?",
        (owned_note,)
    ).fetchone()

    conn.close()

    assert note is None

@pytest.fixture
def second_authenticated_client(baseline_app):
    client = baseline_app.app.test_client()

    credentials = {
        "username": "test_bob",
        "password": "TestPassword456!"
    }

    response = client.post(
        "/register",
        data=credentials
    )
    assert response.status_code == 302

    response = client.post(
        "/login",
        data=credentials
    )
    assert response.status_code == 302

    with client.session_transaction() as session:
        assert "user_id" in session
        assert session["username"] == "test_bob"

    return client

def test_non_owner_cannot_delete(
    baseline_app,
    owned_note,
    second_authenticated_client
):
    client = second_authenticated_client

    response = client.get(
        f"/notes/delete/{owned_note}"
    )

    assert response.status_code == 302

    conn = baseline_app.get_db()

    note = conn.execute(
        "SELECT id FROM notes WHERE id = ?",
        (owned_note,)
    ).fetchone()

    conn.close()

    assert note is not None


def test_non_owner_cannot_download(
    owned_note,
    second_authenticated_client
):
    client = second_authenticated_client

    response = client.get(
        f"/notes/{owned_note}/download"
    )

    assert response.status_code == 404
    assert b"Synthetic test file" not in response.data