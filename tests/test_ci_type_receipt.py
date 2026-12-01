"""Exact-commit receipts require actual nonempty ty evidence, not a success token."""

from __future__ import annotations

from hashlib import sha256
import json
import subprocess
from pathlib import Path

import pytest

from copytrade_pm.pm_ci_receipt import (
    ALL_HASHES,
    REQUIRED_LOGS,
    TypeScope,
    _type_evidence,
    create_receipt,
    type_scope,
    validate_receipt,
)


def git(root: Path, *args: str) -> str:
    return subprocess.run(
        ["git", *args], cwd=root, check=True, capture_output=True, text=True
    ).stdout.strip()


def execution(scope: TypeScope, commit: str) -> str:
    identity = f"checker=ty version=1.0.0 sha={commit} scope_sha256={scope['scope_sha256']}"
    return (
        f"CI_TYPES_START {identity} expected={scope['files']}\n"
        "ty 1.0.0\n"
        f"INFO Indexed {scope['files']} file(s) in 0.01s\n"
        "All checks passed!\n"
        f"CI_TYPES_DONE {identity} files={scope['files']}\n"
    )


@pytest.fixture
def committed_receipt(tmp_path: Path):
    root = tmp_path / "repo"
    root.mkdir()
    git(root, "init", "-q")
    git(root, "config", "user.name", "Receipt fixture")
    git(root, "config", "user.email", "fixture@example.invalid")
    for name in ALL_HASHES:
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("# fixture\n")
    (root / "pyproject.toml").write_text('[tool.ty.src]\ninclude = ["src", "tests"]\n')
    git(root, "add", ".")
    git(root, "commit", "-qm", "receipt fixture")
    commit = git(root, "rev-parse", "HEAD")
    scope = type_scope(root)
    logs = {}
    for name in REQUIRED_LOGS:
        path = root / ".git" / (name + ".input.log")
        path.write_text(
            execution(scope, commit)
            + "CI_RUFF_DONE\nCI_FORMAT_DONE\nCI_CAPABILITIES_DONE\n"
            + "CI_PROJECT_BINDING_DONE\nCI_PROJECT_BINDING_AFTER_TESTS_DONE\n"
            + f"CI_{name.upper()}_DONE\n1 passed in 0.01s\n"
        )
        logs[name] = path
    path = root / ".git" / "receipt.json"
    receipt = create_receipt(root=root, logs=logs, out=path, status="PASS")
    assert receipt["status"] == "PASS", receipt
    return root, commit, path, receipt


def test_complete_receipt_can_be_rechecked(committed_receipt):
    root, commit, path, receipt = committed_receipt
    assert validate_receipt(path, root, commit) == []
    assert receipt["type_checks"]["core"]["files"] > 0
    assert receipt["type_checks"]["market"] == receipt["type_checks"]["core"]


@pytest.mark.parametrize(
    "case",
    [
        "bare_marker",
        "empty",
        "unexecuted",
        "missing_start",
        "missing_end",
        "failed",
        "wrong_version",
        "wrong_count",
        "wrong_scope",
        "stale_sha",
        "duplicate_execution",
    ],
)
def test_rehashed_logs_cannot_promote_missing_or_wrong_type_checks(committed_receipt, case):
    root, commit, path, receipt = committed_receipt
    scope = type_scope(root)
    good = execution(scope, commit)
    if case == "bare_marker":
        bad = "CI_TYPES_DONE\n"
    elif case == "empty":
        bad = good.replace(f"Indexed {scope['files']}", "Indexed 0")
    elif case == "unexecuted":
        bad = good.replace(f"INFO Indexed {scope['files']} file(s) in 0.01s\n", "")
    elif case == "missing_start":
        bad = "\n".join(good.splitlines()[1:]) + "\n"
    elif case == "missing_end":
        bad = "\n".join(good.splitlines()[:-1]) + "\n"
    elif case == "failed":
        bad = good.replace("All checks passed!", "error[invalid-argument-type] rejected")
    elif case == "wrong_version":
        bad = good.replace("1.0.0", "0.0.0")
    elif case == "wrong_count":
        bad = good.replace(f"Indexed {scope['files']}", f"Indexed {scope['files'] + 1}")
    elif case == "wrong_scope":
        bad = good.replace(scope["scope_sha256"], "0" * 64)
    elif case == "stale_sha":
        bad = good.replace(commit, "0" * 40)
    else:
        bad = good + good
    entry = receipt["logs"]["core"]
    log = Path(entry["path"])
    log.write_text(log.read_text().replace(good, bad))
    # Rehashing a bad log cannot bypass semantic verification.
    entry["sha256"] = sha256(log.read_bytes()).hexdigest()
    path.write_text(json.dumps(receipt))
    assert "CI_TYPE_EXECUTION_INVALID:core" in validate_receipt(path, root, commit)


def test_metadata_alone_cannot_claim_checker_success(committed_receipt):
    root, commit, path, receipt = committed_receipt
    del receipt["type_checks"]
    path.write_text(json.dumps(receipt))
    assert "MISSING_OR_INVALID_TYPE_EXECUTION" in validate_receipt(path, root, commit)


def test_receipt_rejects_changed_source_outside_protected_hashes(committed_receipt):
    root, commit, path, _ = committed_receipt
    (root / "tests" / "new_case.py").write_text("value: int = 1\n")
    problems = validate_receipt(path, root, commit)
    assert "CI_RECEIPT_REQUIRES_CLEAN_COMMITTED_TREE" in problems
    assert "CI_TYPE_EXECUTION_INVALID:core" in problems


def test_scope_does_not_silently_follow_narrow_include_filters(committed_receipt):
    root, _, _, _ = committed_receipt
    before = type_scope(root)
    (root / "outside.py").write_text("value: int = 1\n")
    after = type_scope(root)
    assert after["files"] == before["files"] + 1
    assert after["scope_sha256"] != before["scope_sha256"]


def test_no_positive_scope_evidence_for_zero_files():
    scope: TypeScope = {"files": 0, "scope_sha256": "a" * 64}
    assert _type_evidence(execution(scope, "b" * 40), scope, "b" * 40) is None
