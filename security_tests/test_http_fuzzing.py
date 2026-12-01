from hypothesis import given, settings, HealthCheck
from hypothesis import strategies as st

from test_access_control import (
    baseline_app,
    authenticated_client,
)


HTTP_INPUTS = st.one_of(
    st.text(max_size=512),
    st.sampled_from([
        "",
        " ",
        "Türkçe karakterler",
        "你好",
        "😊",
        "A" * 1024,
        "A" * 4096,
        "\n\t",
    ])
)


@settings(
    max_examples=100,
    derandomize=True,
    deadline=None,
    suppress_health_check=[
        HealthCheck.function_scoped_fixture
    ]
)
@given(value=HTTP_INPUTS)
def test_http_fuzz_001_search(
    authenticated_client, value
):
    response = authenticated_client.get(
        "/",
        query_string={"q": value}
    )

    assert response.status_code == 200



def count_rows(module, table):
    assert table in ("users", "notes")

    conn = module.get_db()

    try:
        if table == "users":
            return conn.execute(
                "SELECT COUNT(*) FROM users"
            ).fetchone()[0]

        return conn.execute(
            "SELECT COUNT(*) FROM notes"
        ).fetchone()[0]

    finally:
        conn.close()


@settings(
    max_examples=100,
    derandomize=True,
    deadline=None,
    suppress_health_check=[
        HealthCheck.function_scoped_fixture
    ]
)
@given(value=HTTP_INPUTS)
def test_http_fuzz_002_incomplete_registration(
    baseline_app, value
):
    client = baseline_app.app.test_client()

    before = count_rows(baseline_app, "users")

    response = client.post(
        "/register",
        data={
            "username": value,
            "password": ""
        }
    )

    assert response.status_code == 200
    assert count_rows(baseline_app, "users") == before


@settings(
    max_examples=100,
    derandomize=True,
    deadline=None,
    suppress_health_check=[
        HealthCheck.function_scoped_fixture
    ]
)
@given(value=HTTP_INPUTS)
def test_http_fuzz_003_incomplete_login(
    baseline_app, value
):
    client = baseline_app.app.test_client()

    response = client.post(
        "/login",
        data={
            "username": value,
            "password": ""
        }
    )

    assert response.status_code == 200

    with client.session_transaction() as session:
        assert "user_id" not in session


@settings(
    max_examples=100,
    derandomize=True,
    deadline=None,
    suppress_health_check=[
        HealthCheck.function_scoped_fixture
    ]
)
@given(value=HTTP_INPUTS)
def test_http_fuzz_004_incomplete_note_title(
    baseline_app, authenticated_client, value
):
    before = count_rows(baseline_app, "notes")

    response = authenticated_client.post(
        "/notes/create",
        data={
            "title": value,
            "content": ""
        }
    )

    assert response.status_code == 302
    assert count_rows(baseline_app, "notes") == before


@settings(
    max_examples=100,
    derandomize=True,
    deadline=None,
    suppress_health_check=[
        HealthCheck.function_scoped_fixture
    ]
)
@given(value=HTTP_INPUTS)
def test_http_fuzz_005_incomplete_note_content(
    baseline_app, authenticated_client, value
):
    before = count_rows(baseline_app, "notes")

    response = authenticated_client.post(
        "/notes/create",
        data={
            "title": "",
            "content": value
        }
    )

    assert response.status_code == 302
    assert count_rows(baseline_app, "notes") == before

