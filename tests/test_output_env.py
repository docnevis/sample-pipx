from __future__ import annotations

import pytest

from pipx import main
from pipx.result import OutputFormat


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        pytest.param(None, OutputFormat.HUMAN, id="unset"),
        pytest.param("json", OutputFormat.JSON, id="json"),
        pytest.param(" JSON ", OutputFormat.JSON, id="case-and-space"),
        pytest.param("human", OutputFormat.HUMAN, id="human"),
        pytest.param("yaml", OutputFormat.HUMAN, id="unknown-falls-back"),
    ],
)
def test_pipx_output_sets_the_default_output(
    monkeypatch: pytest.MonkeyPatch, value: str | None, expected: OutputFormat
) -> None:
    if value is None:
        monkeypatch.delenv("PIPX_OUTPUT", raising=False)
    else:
        monkeypatch.setenv("PIPX_OUTPUT", value)
    assert main._default_output() is expected  # noqa: SLF001


def test_pipx_output_reaches_the_parser(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("PIPX_OUTPUT", "json")
    assert main.get_command_parser().parse_args(["list"]).output == OutputFormat.JSON
