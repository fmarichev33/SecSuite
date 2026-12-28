from registry import ResolvedTool
from runner import run_tool


def clean_dragged_path(raw_input: str) -> str:
    return raw_input.strip().strip('"').strip("'")


def print_status_table(tools: list[ResolvedTool]) -> None:
    print("\n=== SecSuite CLI — Единый лаунчер AppSec-утилит ===")
    for tool in tools:
        status = "[READY]  " if tool.is_available else "[MISSING]"
        location = str(tool.executable_path) if tool.executable_path else f"ожидается папка {tool.spec.repo_dir}"
        print(f"  {status} {tool.spec.name:<20} -> {location}")
    print("-" * 55)


def prompt_mask_analyzer(tool: ResolvedTool) -> None:
    mask = input("Введите маску (например, ?u?l?l?l?d?d): ").strip()
    if not mask:
        print("Маска не может быть пустой.")
        return

    algo = input("Алгоритм замера [sha256 / pbkdf2 / scrypt / Enter = стандартный rate]: ").strip().lower()
    args = ["--mask", mask]
    if algo in {"sha256", "pbkdf2", "scrypt"}:
        args.extend(["--benchmark", algo])

    print()
    run_tool(tool, args)


def prompt_file_sig_check(tool: ResolvedTool) -> None:
    raw_path = input("Введите путь к файлу (или перетащите его в окно терминала): ")
    cleaned = clean_dragged_path(raw_path)
    if not cleaned:
        print("Путь не указан.")
        return

    print()
    run_tool(tool, [cleaned])


def prompt_secure_password(tool: ResolvedTool) -> None:
    print()
    run_tool(tool, [])


def run_interactive_menu(tools: list[ResolvedTool]) -> int:
    by_id = {tool.spec.id: tool for tool in tools}
    print_status_table(tools)

    while True:
        print("\nВыберите действие:")
        print("  1. [Mask-Analyzer]      Анализ сложности маски и замер скорости")
        print("  2. [File-Sig-Check]     Проверка файла на подмену расширения")
        print("  3. [SecurePasswordTool] Генерация криптостойкого пароля")
        print("  0. Выход")

        choice = input("\nВаш выбор > ").strip()
        if choice == "0":
            return 0

        if choice == "1":
            tool = by_id["mask-analyzer"]
            if not tool.is_available:
                print(f"Репозиторий {tool.spec.repo_dir} не найден рядом с SecSuite.")
                continue
            prompt_mask_analyzer(tool)
        elif choice == "2":
            tool = by_id["file-sig-check"]
            if not tool.is_available:
                print(f"Бинарник {tool.spec.repo_dir} не найден. Сначала соберите проект через CMake.")
                continue
            prompt_file_sig_check(tool)
        elif choice == "3":
            tool = by_id["secure-password"]
            if not tool.is_available:
                print(f"Репозиторий {tool.spec.repo_dir} не найден рядом с SecSuite.")
                continue
            prompt_secure_password(tool)
        else:
            print("Неизвестный пункт меню.")

    return 0