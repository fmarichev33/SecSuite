# SecSuite

Кроссплатформенный CLI-лаунчер, объединяющий утилиты информационной безопасности из 10-недельного челленджа программирования в единую точку входа.

## Included Tools

* **Mask-Analyzer** — расчёт сложности парольных масок и замер скорости хешей (`SHA-256`, `PBKDF2`, `scrypt`).
* **File-Sig-Check** — детектор подменённых расширений файлов по magic bytes на C++20.
* **SecurePasswordTool** — генератор криптостойких паролей на базе `secrets`.

## Setup

Клонируйте репозитории в одну родительскую директорию (рядом друг с другом):

```bash
git clone https://github.com
cd SecSuite
python3 -m venv .venv
source .venv/bin/activate
```

*(На Windows используйте `.\.venv\Scripts\Activate.ps1` для активации окружения.)*

## Usage

```bash
python main.py          # Интерактивное меню
python main.py --check  # Проверка доступности модулей
```

## Checks

```bash
python -m pip install pytest bandit
python -m pytest -v
bandit -r . -x ./.venv,./tests
```

Disclaimer: This tool is developed strictly for educational purposes and authorized security testing.
