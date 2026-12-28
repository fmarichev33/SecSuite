import subprocess  # nosec B404
import sys
from pathlib import Path

from registry import ResolvedTool


def find_python_executable(repo_dir: Path) -> str:
    venv_candidates = (
        repo_dir / ".venv" / "bin" / "python",
        repo_dir / ".venv" / "Scripts" / "python.exe",
    )
    for candidate in venv_candidates:
        if candidate.is_file():
            return str(candidate)
    return sys.executable


def build_command(tool: ResolvedTool, args: list[str]) -> list[str]:
    if not tool.is_available or tool.executable_path is None:
        raise FileNotFoundError(f"Инструмент '{tool.spec.name}' не найден на диске")

    if tool.spec.kind == "python":
        python_bin = find_python_executable(tool.executable_path.parent)
        return [python_bin, str(tool.executable_path), *args]

    return [str(tool.executable_path), *args]


def run_tool(tool: ResolvedTool, args: list[str]) -> int:
    command = build_command(tool, args)
    # shell=False по умолчанию — защита от Command Injection (bandit B603)
    completed = subprocess.run(command, check=False)  # nosec B603
    return completed.returncode
