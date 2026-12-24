import ast
import json
from datetime import date
from importlib.resources import files

import pytest

from flake8_llm_sunset import ModelExpiryChecker
from flake8_llm_sunset.checker import _GEMINI_DEVELOPER_API_DEPRECATIONS


MODEL_DATA = json.loads(
    files("flake8_llm_sunset")
    .joinpath("model_shutdowns.json")
    .read_text(encoding="utf-8")
)


def test_model_data_is_not_empty():
    assert MODEL_DATA


@pytest.mark.parametrize("model, details", MODEL_DATA.items(), ids=MODEL_DATA)
def test_model_data_schema(model, details):
    assert isinstance(model, str) and model and model.strip() == model
    assert set(details) == {"shutdown_date", "earliest"}
    assert type(details["earliest"]) is bool
    shutdown_date = details["shutdown_date"]
    assert date.fromisoformat(shutdown_date).isoformat() == shutdown_date


def test_checker_loads_all_bundled_models(monkeypatch):
    monkeypatch.delenv("GOOGLE_GENAI_USE_VERTEXAI", raising=False)
    models = list(MODEL_DATA)
    checker = ModelExpiryChecker(ast.parse(f"MODELS = {models!r}"))
    checker.today = lambda: date.max

    assert [error[2].split("'")[1] for error in checker.run()] == models


@pytest.mark.parametrize(
    "model, replacements",
    _GEMINI_DEVELOPER_API_DEPRECATIONS.items(),
    ids=_GEMINI_DEVELOPER_API_DEPRECATIONS,
)
def test_developer_api_deprecations_schema(model, replacements):
    assert isinstance(model, str) and model and model.strip() == model
    assert isinstance(replacements, tuple) and replacements
    assert all(
        isinstance(item, str) and item and item.strip() == item
        for item in replacements
    )


def test_bundled_developer_api_deprecations(monkeypatch):
    source = 'MODELS = ["gemini-4-argon", "gemini-4-hydrogen"]'

    monkeypatch.delenv("GOOGLE_GENAI_USE_VERTEXAI", raising=False)
    checker = ModelExpiryChecker(ast.parse(source))
    checker.today = lambda: date(2026, 12, 25)
    assert list(checker.run()) == []

    monkeypatch.setenv("GOOGLE_GENAI_USE_VERTEXAI", "false")
    checker = ModelExpiryChecker(ast.parse(source))
    checker.today = lambda: date(2026, 12, 25)
    assert [error[2] for error in checker.run()] == [
        "LSG003 Gemini model 'gemini-4-argon' is deprecated "
        "(recommended: gemini-4-carbon, gemini-4-neon)",
        "LSG003 Gemini model 'gemini-4-hydrogen' is deprecated "
        "(recommended: gemini-helium)",
    ]
