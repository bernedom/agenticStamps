import pytest

from agentic_stamps.cli import main


def test_main_prints_version(capsys: pytest.CaptureFixture[str]) -> None:
    main()
    out = capsys.readouterr().out
    assert "agentic-stamps" in out
    assert "0.1.0" in out
