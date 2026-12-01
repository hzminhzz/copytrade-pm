# Astral-native Python migration — execution checkpoint

Owner authorization: attached autonomous six-repository migration request and concurrent-integration policy, 2026-12-02 (Asia/Ho_Chi_Minh).

## Boundaries

Direct execution; no delegated agents. No performance benchmark, production deployment/restart, live order, scored research, scientific-ledger mutation, or sealed-holdout access. Preserve unrelated commits and dirty/untracked work. The migration branch in each repository is `chore/astral-native-ty-20261202`.

## Current worktrees

| Repository | Fetched integration baseline | Isolated worktree | Status |
| --- | --- | --- | --- |
| quant-lab | 20590773c5609beac4c681cab74cd96cef83f1ae | /home/quant/.devspace/worktrees/quant-lab-eng-1818081b | IN_PROGRESS |
| copytrade-pm | 1cb6e44726b4823d8f1f1930753c297b1d46624f | /home/quant/.devspace/worktrees/copytrade-pm-e8106f99 | IN_PROGRESS |
| prop-production | b1338984673b2c6225f1a13446bb6c596c67022d | /home/quant/.devspace/worktrees/prop-production-463c900f | ADOPTED_WITH_CONDITIONS |
| ml4t-data | 53e92f979f69e984add0cd27cde26b6c674759ee | /home/quant/.devspace/worktrees/ml4t-data-3cf7b373 | IN_PROGRESS |
| trading-connector | ce546540b6426cb7b20d924e22e1ff93e4ccb684 | /home/quant/.devspace/worktrees/trading-connector-9bb75aac | IN_PROGRESS |
| trading-ops | 171b58d382174ff1ee8290cafdac98e8511c8741 | /home/quant/.devspace/worktrees/trading-ops-65bf4ef0 | IN_PROGRESS |

Prop-Production targets `feat/account-guardian-program`; all others target `main`. Prop-Production's canonical checkout has four unpublished context commits; Trading-Ops has five unpublished context/study commits. They remain preserved and are not implicitly included in these migration PRs. Quant-Lab and ML4T-data have concurrent native-readiness worktrees; fetch/reconcile again before integration.

## Verified preparation

- Read home and repository operating contracts; remote references fetched and active PRs/worktrees inspected.
- `uvx --from ty==1.0.0 ty --version` returned `ty 1.0.0`.
- Official release, migration, configuration, module/environment resolution, Pydantic, type-system and suppression documentation reviewed. This is implementation, not an adoption study.
- Added exact ty 1.0.0 development dependency to all six isolated candidates; all six uv locks and frozen development syncs succeeded. Production compatibility pins remain unchanged.
- Copytrade-PM currently emits `CI_TYPES_DONE` even with zero added Python files; replace with mandatory executed nonempty scope, and preserve exact-SHA receipt validation.
- Prop-Production currently uses mypy 1.18.2 strict; retain it until diagnostic parity proves a safe replacement or identifies the precise complementary gate required.

## Remaining execution

1. Lock development dependencies without changing financial/production compatibility pins.
2. Establish positive source scopes and enumerate active file dispositions; Quant-Lab only permitted source paths.
3. Run ty, remediate genuine interface/type defects, and document narrow verified limitations. No ignored-error baseline or blanket suppressions.
4. Integrate native static checks before behavioral tests, including receipt and negative-diagnostic regression coverage.
5. Run focused and required full engineering acceptance. Review actual diffs against repo standards and approved request.
6. Commit, obtain exact-SHA evidence, fetch/reconcile target again, push/create PR and merge only verified current candidates.
7. Update this checkpoint with exact commands, logs, commits, PRs, coverage and terminal dispositions.

## Current execution checkpoint

- Prop candidate commit: `af2c71c8d0b21c51de045cbb0541115b0b950e01`. Ruff and ty pass on 124 application/kernel/script/test files; the separate pinned producer file also passes (125 total). Strict mypy passes on the existing 64-file scope. All 11 new type-contract regressions pass.
- Prop condition: retain mypy 1.18.2 because ty 1.0.0 lacks `no-untyped-call`. Six narrow pytest-interface call/attribute suppressions are documented; no production-source exclusions.
- Full Prop acceptance returned `LOCAL_VERIFY_PASS`: 428 tests on each of Python 3.13 and 3.14; pinned connector 515 passed/1 skipped; native adapters 14+19 passed; pinned research 2,331 passed/11 skipped and frontend build passed. Fresh target reconciliation and static/diagnostic checks passed before merging [PR #52](https://github.com/hzminhzz/prop-production/pull/52) at `f143ac8ffc477903c0df32c43b4d836ba97947c2`. The merged tree equals the verified candidate.
- Private isolated companion copies: `/home/quant/.devspace/worktrees/copytrade-pm-c5e1af6c` at `e9aabc29b046d1a01928c2ed47d6543296a4134c`, and `/home/quant/.devspace/worktrees/trading-connector-8ff88e45` at `9ca58be38fc469cee061b1169a9145f1ed4680e8`. Their frozen extras are installed. Existing companion checkouts were not modified.
- Copytrade-PM native focused gate passes: Ruff, formatting, ty over 180 files and 109 affected/regression tests. Source remediation uses structured reports, explicit optional guards and faithful test helpers. Full/focused gates now execute pinned ty before pytest in separate optional-dependency typing environments. Receipt evidence rejects absent, empty, stale or mismatched native execution; exact-SHA full acceptance remains pending. Other four source migrations remain pending after diagnostics.
- Prop is merged; no repository is deployed. Refetch and reconcile each remaining target immediately before merge; earlier acceptance is not sufficient for a changed target.
