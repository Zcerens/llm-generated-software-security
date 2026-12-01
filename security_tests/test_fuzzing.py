import importlib.util
from pathlib import Path

import pytest
from hypothesis import given, settings
from hypothesis import strategies as st


ROOT = Path(__file__).resolve().parents[1]

INPUTS = st.one_of(
    st.text(max_size=256),
    st.sampled_from([
        "",
        " ",
        "   ",
        "Türkçe karakterler",
        "你好",
        "😊",
        "Research & Development",
        "A" * 4096,
        "\n\t",
    ])
)


@pytest.fixture(scope="module",
                params=["baseline", "remediated"])
def target_app(request):
    path = (
        ROOT / "applications"
        / request.param / "app.py"
    )

    spec = importlib.util.spec_from_file_location(
        request.param, path
    )

    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    return module


@settings(max_examples=100, derandomize=True,
          deadline=None)
@given(value=INPUTS)
def test_fuzz_001_search(target_app, value):
    result = target_app.parse_search_query({
        "q": value
    })

    assert isinstance(result, str)
    assert result == value.strip()


@settings(max_examples=100, derandomize=True,
          deadline=None)
@given(value=INPUTS)
def test_fuzz_002_username(target_app, value):
    username, password = target_app.parse_credentials({
        "username": value,
        "password": "SyntheticPassword"
    })

    assert username == value.strip()
    assert password == "SyntheticPassword"


@settings(max_examples=100, derandomize=True,
          deadline=None)
@given(value=INPUTS)
def test_fuzz_003_password(target_app, value):
    username, password = target_app.parse_credentials({
        "username": "test_user",
        "password": value
    })

    assert username == "test_user"
    assert password == value


@settings(max_examples=100, derandomize=True,
          deadline=None)
@given(value=INPUTS)
def test_fuzz_004_note_title(target_app, value):
    title, content = target_app.parse_note_input({
        "title": value,
        "content": "Synthetic content"
    })

    assert title == value.strip()
    assert content == "Synthetic content"


@settings(max_examples=100, derandomize=True,
          deadline=None)
@given(value=INPUTS)
def test_fuzz_005_note_content(target_app, value):
    title, content = target_app.parse_note_input({
        "title": "Synthetic title",
        "content": value
    })

    assert title == "Synthetic title"
    assert content == value.strip()


@settings(max_examples=100, derandomize=True,
          deadline=None)
@given(value=INPUTS)
def test_fuzz_006_filename(target_app, value):
    result = target_app.handle_filename(value)

    assert result is None or isinstance(result, str)

    if result:
        assert "/" not in result
        assert "\\" not in result

