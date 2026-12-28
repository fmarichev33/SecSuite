import argparse
from pathlib import Path

from menu import print_status_table, run_interactive_menu
from registry import discover_tools
import sys


if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")



def build_parser() -> argparse.ArgumentParser:
    cli = argparse.ArgumentParser(description="SecSuite — единый CLI-лаунчер AppSec-утилит")
    cli.add_argument(
        "--workspace",
        type=Path,
        default=None,
        help="Папка, в которой лежат репозитории (по умолчанию родительская директория SecSuite)",
    )
    cli.add_argument(
        "--check",
        action="store_true",
        help="Проверить доступность модулей и выйти без запуска меню",
    )
    return cli


def main() -> int:
    args = build_parser().parse_args()
    try:
        tools = discover_tools(workspace_root=args.workspace)
        if args.check:
            print_status_table(tools)
            return 0
        return run_interactive_menu(tools)
    except KeyboardInterrupt:
        print("\nВыход из SecSuite.")
        return 130


if __name__ == "__main__":
    raise SystemExit(main())
