"""Проверка замечаний Bandit, допустимых только в тестовых сценариях."""

import json
import subprocess
from collections import Counter
from pathlib import Path


def reviewed(rule, path, line, code):
    if rule == "B101":
        return line.startswith("assert ")
    if rule == "B105" and path.name in {
        "TestServerlessAccountManagerAuth.py",
        "TestServerlessClientIntegrationAuth.py",
        "TestServerlessClientIntegrationData.py",
    }:
        return line.split("#")[0].strip() in {
            'correct_password = "somePassword"',
            'incorrect_password = "somePassword"',
            'incorrect_password = "wrongPassword"',
        }
    if path != Path("tests/ru/hse/client/TestServerClientSystem.py"):
        return False
    if rule == "B404":
        return line == "from subprocess import PIPE, Popen, TimeoutExpired"
    if rule == "B603":
        return (
            line == 'with log.open("wb") as output, Popen('
            and '[java, "-jar", str(jar), str(port)]' in code
            and "shell=" not in code
        )
    return False


def main():
    result = subprocess.run(
        ["bandit", "-r", "tests", "-f", "json"], capture_output=True, text=True
    )
    print(result.stderr, end="")
    if result.returncode not in (0, 1):
        raise SystemExit(result.returncode)
    report = json.loads(result.stdout)
    if report["errors"] or not report["metrics"]["_totals"]["loc"]:
        raise SystemExit(f'Incomplete scan: {report["errors"]}')
    issues = report["results"]
    if result.returncode != int(bool(issues)):
        raise SystemExit("Unexpected Bandit status")
    print(f"$ bandit -r tests -f json (exit {result.returncode})")
    counts = Counter()
    unexpected = []
    for issue in issues:
        path = Path(issue["filename"])
        number = issue["line_number"]
        rule = issue["test_id"]
        line = path.read_text(encoding="utf-8").splitlines()[number - 1].strip()
        counts[rule] += 1
        if not reviewed(rule, path, line, issue["code"]):
            unexpected.append(f"{path}:{number} {rule} {issue['issue_text']}")
    for rule, count in sorted(counts.items()):
        print(f"{rule}: {count}")
    print(f"Unreviewed findings: {len(unexpected)}")
    if unexpected:
        raise SystemExit("\n".join(unexpected))


if __name__ == "__main__":
    main()
