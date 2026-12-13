"""Последовательный запуск локально и в GitHub Actions."""

import os
import platform
import subprocess
from pathlib import Path

CHECKS = [
    ("1. Black", "black --check --diff src tests scripts vulture_whitelist.py"),
    ("2. Flake8", "flake8 src --extend-ignore=CCR001"),
    (
        "3. Когнитивная сложность",
        "flake8 src --select=CCR001 --max-cognitive-complexity=7",
    ),
    ("4. Pyrefly", "pyrefly check"),
    ("5. Vulture · src", "vulture src vulture_whitelist.py"),
    ("5а. Vulture · tests", "vulture tests scripts/vulture_tests.py"),
    ("6. Bandit · src", "bandit -r src"),
    ("6а. Bandit · tests", "python scripts/check_test_bandit.py"),
    ("7. Тесты", "python -m pytest -q"),
]


def main():
    target = Path("reports/results.md")
    target.parent.mkdir(exist_ok=True)
    commit = os.getenv("GITHUB_SHA", "локальный запуск")
    with target.open("w", encoding="utf-8") as report:
        print("# Статический анализ и тесты\n", file=report)
        print(
            f"Python {platform.python_version()} · {platform.system()} · `{commit}`\n",
            file=report,
        )
        for title, command in CHECKS:
            print(f"$ {command}", flush=True)
            result = subprocess.run(
                command.split(),
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                encoding="utf-8",
                errors="replace",
            )
            print(result.stdout, end="")
            output = result.stdout.rstrip().replace(str(Path.cwd()), ".")
            print(
                f"## {title}\n\n`{command}`\n\nКод возврата **{result.returncode}**\n",
                file=report,
            )
            if output:
                print(f"````text\n{output}\n````\n", file=report)
            else:
                print("Нет сообщений.\n", file=report)
            if result.returncode:
                raise SystemExit(result.returncode)
        print("**Все этапы пройдены.**", file=report)


if __name__ == "__main__":
    main()
