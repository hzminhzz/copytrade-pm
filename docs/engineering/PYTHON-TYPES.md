# Python typing and native CI

## Commands and ownership

The canonical development stack is uv, Ruff, ty **1.0.0**, and pytest. The exact ty pin belongs to the development group in `pyproject.toml` and `uv.lock`. Python 3.14 is the supported minimum. Financial package revisions remain separately pinned under `tool.uv.sources`.

```bash
# Edit-time feedback: all static checks, then selected behavioral tests.
scripts/ci_focused.sh tests/test_ty_contracts.py tests/test_ci_type_receipt.py

# Type-only feedback, with optional adapter dependencies isolated.
bash scripts/ci_types.sh focused

# Acceptance: clean committed candidate, both dependency profiles and receipt.
scripts/ci.sh all
```

Full and focused CI execute Ruff check, the existing Ruff format check, and ty before pytest. Both use the same small native type command. No external pyright discovery or new-files-only gate remains. A focused pass never creates a full receipt.

Core behavioral tests retain their dependency-minimal environment. Market behavioral tests retain the existing market extra. Static checking uses separate `.venv-ci-types-core`, `.venv-ci-types-market`, or `.venv-ci-types-focused` environments with frozen development, market and market-stream dependencies. This allows checking optional Polars/CCXT interfaces without accidentally making core optional-dependency tests pass through installed extras. Every environment binds the package to this worktree.

## Coverage

ty checks `src/`, `scripts/`, `tests/` and retained experiment files, including test helpers and source not changed by the current PR. The expected inventory comes independently from Git-owned Python files, including new untracked files during focused work. Native indexed-file count must equal that inventory after the exact historical exclusions below. An empty include filter, an omitted directory or a new Python file outside the configured roots fails the type gate.

The independent inventory hashes sorted relative paths. Full receipts also bind the commit tree, lock, checker configuration, gate scripts and protected sources. The core and market logs must each contain one complete start/end pair, exact checker version, matching revision and scope digest, a positive native indexed count, and native success output. A bare `CI_TYPES_DONE` token is insufficient. Validation rechecks log contents and hashes, metadata, current inventory and the clean current commit. Rehashing a failed or stale log cannot promote it.

## Historical file dispositions

The appliance consolidation commit `5bd8f13dfa1d628f09172e6f54c99a82d64384c5` removed the executable owners below. Their retained historical consumers are excluded by exact filename, not a directory glob. No active source, current financial kernel, adapter or current test helper is excluded.

| Retained file | Disposition and deleted owner |
| --- | --- |
| `experiments/pydantic_wallet_health/cases.py` | Historical pilot input for deleted `pm_agent_trace_eval` |
| `experiments/pydantic_wallet_health/contracts.py` | Historical pilot contracts for deleted `pm_agent_trace_eval` |
| `experiments/pydantic_wallet_health/evaluate.py` | Historical pilot evaluator importing deleted `pm_agent_trace_eval` |
| `experiments/pydantic_wallet_health/tests/test_wallet_eval.py` | Historical evaluator tests at the original experiment revision |
| `tests/test_backfill_reservoir_cohorts.py` | Retained test of deleted `scripts/backfill_reservoir_six_from_july.py` |
| `tests/test_catalog_reservoir_six_portfolios.py` | Retained test of deleted `scripts/catalog_reservoir_six_portfolios.py` |
| `tests/test_pilot_reservoir_wallet_scoped.py` | Retained test of deleted `scripts/pilot_reservoir_wallet_scoped.py` |

Reproduce these historical consumers at their original revisions. Do not restore deleted production machinery or install obsolete dependencies just to type them. Their original runtime skip guards and assertions remain unchanged.

## Diagnostic policy and limitations

Standard `type: ignore` comments do not suppress ty diagnostics. Blanket ignores are errors. Five narrow ty comments exist only on deliberate invalid-input calls in existing tests: three strict Pydantic source cases, one null identity and one extra Fill field. The tests still assert runtime rejection. Production source has no ty suppressions or error baseline.

Structured reports use TypedDicts; heterogeneous provider/JSON input remains validated at its owning boundary. Explicit optional checks preserve fail-closed behavior. Test factories use typed constructors and dataclass replacement; valid test doubles implement the existing protocol.

ty does not enforce mypy's `no-untyped-call` rule. Copytrade-PM previously had no executable strict-mypy gate; its old documented external pyright path checked only newly added files. This migration does not claim strict-mypy equivalence. Prop-Production retains that complementary checker under its own contract.

`tests/test_ty_contracts.py` invokes the pinned native checker against invalid temporary programs covering arguments, returns, Optional arithmetic, assignments, attributes, protocols, dataclasses, literals, TypedDicts, strict Pydantic construction and the shared kernel. It also proves valid kernel use and demonstrates why zero-file exit status is not acceptance evidence. `tests/test_ci_type_receipt.py` exercises exact-commit receipt revalidation and invalid, empty, absent, stale, duplicated and rehashed checker evidence.

## Scope of acceptance

This migration changes development verification and exposes existing runtime invariants to the checker. Existing accounting, PIT, checkpoint, roster, fixed-k, replay, fault and authority suites remain required. Passing engineering gates does not grant scientific qualification, runtime activation or trading authority.
