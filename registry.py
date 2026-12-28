from dataclasses import dataclass
from pathlib import Path
from typing import Literal

ToolKind = Literal["python", "binary"]


@dataclass(frozen=True)
class ToolSpec:
    id: str
    name: str
    description: str
    kind: ToolKind
    repo_dir: str
    candidates: tuple[str, ...]


@dataclass(frozen=True)
class ResolvedTool:
    spec: ToolSpec
    executable_path: Path | None

    @property
    def is_available(self) -> bool:
        return self.executable_path is not None


DEFAULT_TOOLS: tuple[ToolSpec, ...] = (
    ToolSpec(
        id="mask-analyzer",
        name="Mask-Analyzer",
        description="Оценка сложности масок JtR и замер скорости хешей (SHA-256 / PBKDF2 / scrypt)",
        kind="python",
        repo_dir="Mask-Analyzer",
        candidates=("main.py",),
    ),
    ToolSpec(
        id="file-sig-check",
        name="File-Sig-Check",
        description="Детектор подменённых расширений файлов по magic bytes (C++20)",
        kind="binary",
        repo_dir="File-Sig-Check",
        candidates=(
            "build/file-sig-check",               # CMake в Linux / Debian
            "build/Release/file-sig-check.exe",   # CMake (MSVC) в Windows
            "file-sig-check",                     # Прямая сборка g++ в Linux
            "file-sig-check.exe",                 # Прямая сборка в Windows
        ),
    ),
    ToolSpec(
        id="secure-password",
        name="SecurePasswordTool",
        description="Генератор криптостойких паролей на основе secrets",
        kind="python",
        repo_dir="SecurePasswordTool",
        candidates=("main.py", "password_generator.py"),
    ),
)


def default_workspace_root() -> Path:
    # Родительская папка, в которой лежат все репозитории рядом с SecSuite
    return Path(__file__).resolve().parent.parent


def resolve_tool(spec: ToolSpec, workspace_root: Path) -> ResolvedTool:
    repo_path = workspace_root / spec.repo_dir
    for relative in spec.candidates:
        candidate = repo_path / relative
        if candidate.is_file():
            return ResolvedTool(spec=spec, executable_path=candidate)
    return ResolvedTool(spec=spec, executable_path=None)


def discover_tools(
    workspace_root: Path | None = None,
    specs: tuple[ToolSpec, ...] = DEFAULT_TOOLS,
) -> list[ResolvedTool]:
    root = default_workspace_root() if workspace_root is None else workspace_root
    return [resolve_tool(spec, root) for spec in specs]
