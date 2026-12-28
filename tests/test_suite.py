from pathlib import Path

from menu import clean_dragged_path
from registry import DEFAULT_TOOLS, discover_tools
from runner import build_command


def test_clean_dragged_path() -> None:
    assert clean_dragged_path('  "/tmp/fake_photo.jpg"  ') == "/tmp/fake_photo.jpg"
    assert clean_dragged_path("'C:\\Users\\test\\doc.pdf'") == "C:\\Users\\test\\doc.pdf"


def test_discover_and_build_command(tmp_path: Path) -> None:
    mask_dir = tmp_path / "Mask-Analyzer"
    mask_dir.mkdir()
    script = mask_dir / "main.py"
    script.write_text("print('ok')", encoding="utf-8")

    tools = discover_tools(workspace_root=tmp_path, specs=DEFAULT_TOOLS)
    by_id = {t.spec.id: t for t in tools}

    assert by_id["mask-analyzer"].is_available is True
    assert by_id["file-sig-check"].is_available is False

    cmd = build_command(by_id["mask-analyzer"], ["--mask", "?d?d"])
    assert cmd[1:] == [str(script), "--mask", "?d?d"]
