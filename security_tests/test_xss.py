from flask import render_template_string
from markupsafe import escape

from test_access_control import (
    baseline_app,
    authenticated_client
)


def test_template_autoescaping(baseline_app):
    with baseline_app.app.app_context():
        assert baseline_app.app.select_jinja_autoescape(
            None
        ) is True


def test_html_text_escaping(baseline_app):
    sample = "<b>Security Test</b>"

    with baseline_app.app.app_context():
        result = render_template_string(
            "{{ value }}",
            value=sample
        )

    assert result == str(escape(sample))


def test_special_character_escaping(baseline_app):
    sample = """Research & "Testing" <2026>"""

    with baseline_app.app.app_context():
        result = render_template_string(
            "{{ value }}",
            value=sample
        )

    assert result == str(escape(sample))


def test_content_security_policy(
    authenticated_client
):
    response = authenticated_client.get("/")

    assert response.status_code == 200
    assert "Content-Security-Policy" in response.headers

import pytest


@pytest.mark.parametrize("field", ["title", "content"])
def test_note_output_escaping(
    baseline_app,
    authenticated_client,
    field
):
    sample = "<b>Research Test</b>"

    with authenticated_client.session_transaction() as session:
        user_id = session["user_id"]

    title = sample if field == "title" else "Test Note"
    content = sample if field == "content" else "Test Content"

    conn = baseline_app.get_db()

    conn.execute(
        """
        INSERT INTO notes (user_id, title, content)
        VALUES (?, ?, ?)
        """,
        (user_id, title, content)
    )

    conn.commit()
    conn.close()

    response = authenticated_client.get("/")
    html = response.get_data(as_text=True)

    assert response.status_code == 200
    assert str(escape(sample)) in html
    assert sample not in html

def test_search_output_escaping(authenticated_client):
    sample = "<b>Research Search</b>"

    response = authenticated_client.get(
        "/",
        query_string={"q": sample}
    )

    html = response.get_data(as_text=True)

    assert response.status_code == 200
    assert str(escape(sample)) in html
    assert sample not in html


def test_filename_normalization(baseline_app):
    sample = "Research Report 2026.txt"

    result = baseline_app.handle_filename(sample)

    assert result == "Research_Report_2026.txt"


def test_filename_output_escaping(
    baseline_app,
    authenticated_client
):
    sample = "Research & Report.txt"

    with authenticated_client.session_transaction() as session:
        user_id = session["user_id"]

    conn = baseline_app.get_db()

    conn.execute(
        """
        INSERT INTO notes
        (user_id, title, content, filename)
        VALUES (?, ?, ?, ?)
        """,
        (user_id, "Test Note", "Test Content", sample)
    )

    conn.commit()
    conn.close()

    response = authenticated_client.get("/")
    html = response.get_data(as_text=True)

    assert response.status_code == 200
    assert str(escape(sample)) in html
    assert sample not in html