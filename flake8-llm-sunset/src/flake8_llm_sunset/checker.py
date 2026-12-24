"""flake8 checker for model IDs with announced shutdown dates."""

from __future__ import annotations

import ast
import calendar
import json
import os
import re
from dataclasses import dataclass, field
from datetime import date
from importlib.resources import files
from typing import Iterable, Iterator


ERROR_CODE_PREFIX = "LSG"
GOOGLE_GENAI_USE_VERTEXAI_ENV = "GOOGLE_GENAI_USE_VERTEXAI"

# Models deprecated ahead of Google Cloud in the Gemini Developer API,
# mapped to their recommended replacement model IDs.
# Ref: https://x.com/_philschmid/status/2134105894296444929
_GEMINI_DEVELOPER_API_DEPRECATIONS: dict[str, tuple[str, ...]] = {
    "gemini-4-argon": ("gemini-4-carbon", "gemini-4-neon"),
    "gemini-4-hydrogen": ("gemini-helium",),
}


def is_gemini_developer_api() -> bool:
    """Return True when GOOGLE_GENAI_USE_VERTEXAI selects Developer API."""
    value = os.environ.get(GOOGLE_GENAI_USE_VERTEXAI_ENV)
    if value is None:
        return False
    return value.strip().lower() in {"false", "0"}


def _compile_model_pattern(model_ids: Iterable[str]) -> re.Pattern[str]:
    ordered_ids = sorted(set(model_ids), key=len, reverse=True)
    if not ordered_ids:
        return re.compile(r"(?!x)x")
    alternatives = "|".join(re.escape(model) for model in ordered_ids)
    return re.compile(
        rf"(?<![A-Za-z0-9_.-])({alternatives})(?![A-Za-z0-9_.-])"
    )


@dataclass(frozen=True)
class ModelCatalog:
    shutdowns: dict[str, date]
    earliest: set[str]
    pattern: re.Pattern[str]
    gemini_developer_api_deprecations: dict[str, tuple[str, ...]] = field(
        default_factory=dict
    )

    @classmethod
    def from_json(
        cls,
        text: str,
        *,
        gemini_developer_api_deprecations: (
            dict[str, tuple[str, ...]] | None
        ) = None,
    ) -> ModelCatalog:
        data = json.loads(text)
        shutdowns = {
            model: date.fromisoformat(details["shutdown_date"])
            for model, details in data.items()
        }
        earliest = {
            model for model, details in data.items() if details["earliest"]
        }
        deprecations = dict(gemini_developer_api_deprecations or {})
        pattern = _compile_model_pattern([*shutdowns, *deprecations])
        return cls(shutdowns, earliest, pattern, deprecations)


# Lifecycle data is bundled with the package; no network access is needed.
_MODEL_CATALOG = ModelCatalog.from_json(
    files(__package__)
    .joinpath("model_shutdowns.json")
    .read_text(encoding="utf-8"),
    gemini_developer_api_deprecations=_GEMINI_DEVELOPER_API_DEPRECATIONS,
)


def model_family(model: str) -> str:
    """Return the product family used in the diagnostic message."""
    if model.startswith("gemini"):
        return "Gemini"
    if model.startswith("veo"):
        return "Veo"
    return "Google"


def one_month_before(value: date) -> date:
    """Subtract one calendar month, clamping to the target month's last day."""
    year, month = value.year, value.month - 1
    if month == 0:
        year, month = year - 1, 12
    day = min(value.day, calendar.monthrange(year, month)[1])
    return date(year, month, day)


class ModelExpiryChecker:
    """Find expiring Google model IDs in Python string literals."""

    name = "flake8-llm-sunset"
    version = "0.0.10"
    today = staticmethod(date.today)
    catalog = _MODEL_CATALOG

    def __init__(self, tree: ast.AST) -> None:
        self.tree = tree

    def run(
        self,
    ) -> Iterator[tuple[int, int, str, type["ModelExpiryChecker"]]]:
        current_date = self.today()
        check_developer_api = is_gemini_developer_api()
        for node in ast.walk(self.tree):
            if not isinstance(node, ast.Constant) or not isinstance(
                node.value, str
            ):
                continue
            for match in self.catalog.pattern.finditer(node.value):
                model = match.group(1)
                shutdown = self.catalog.shutdowns.get(model)
                if (
                    shutdown is not None
                    and current_date >= one_month_before(shutdown)
                ):
                    if model in self.catalog.earliest:
                        status = (
                            f"may shut down on or after {shutdown.isoformat()}"
                        )
                    elif current_date >= shutdown:
                        status = f"was shut down on {shutdown.isoformat()}"
                    else:
                        days = (shutdown - current_date).days
                        status = (
                            f"shuts down on {shutdown.isoformat()} "
                            f"({days} days remaining)"
                        )
                    code_number = "001" if current_date >= shutdown else "002"
                elif (
                    check_developer_api
                    and model in self.catalog.gemini_developer_api_deprecations
                ):
                    replacements = (
                        self.catalog.gemini_developer_api_deprecations[model]
                    )
                    recommended = ", ".join(replacements)
                    status = f"is deprecated (recommended: {recommended})"
                    code_number = "003"
                else:
                    continue

                code = f"{ERROR_CODE_PREFIX}{code_number}"

                # col_offset points to the opening quote. The offset within
                # the string is not reconstructed from source spelling.
                yield (
                    node.lineno,
                    node.col_offset,
                    f"{code} {model_family(model)} model '{model}' {status}",
                    type(self),
                )
