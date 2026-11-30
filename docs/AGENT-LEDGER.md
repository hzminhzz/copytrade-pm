# Agent ledger — copytrade-pm

Generated inventory for the compiled context layer. **Nothing in this file is a
deletion order.** Each entry is a candidate that needs the owner's decision, and
the method that produced it is stated so the next session can re-run it.

Refresh the atlas (authority map, module coverage, CLI, doc index):

```
uv run --frozen python scripts/aistudio/build_atlas.py     # or python3, stdlib only
```

Generate or refresh the agent skill:

```
PATH=$HOME/.hermes/node/bin:$PATH uv run --frozen python scripts/aistudio/pack.py --skill
```

## What the layer says

State owners (atlas §1): FactStore, RosterStore, CWSA observation, PM03 accounting, the appliance lifecycle, capability validation and the CI merge gate. Protected execution is not here — it belongs to prop-production.

## Inventory

| Measure | Value |
|---|---|
| Tracked files | 429 |
| Python files | 181 |
| Test files | 78 |
| Docs (`docs/**/*.md`) | 205 |
| Uncommitted (modified) | 0 |
| Uncommitted (untracked) | 8 |
| Byte-identical doc duplicates | 0 |

### Oldest docs (last touched)

| Doc | Last commit |
|---|---|
| `docs/PM-01-2026-10-31-direct-execution.md` | 2026-10-31 |
| `docs/PM-01-fill-only.md` | 2026-10-31 |
| `docs/PM-01-propr-90pct-scope.md` | 2026-10-31 |
| `docs/PM-01-replay.md` | 2026-10-31 |
| `docs/PM-02-goal.md` | 2026-10-31 |
| `docs/PM-02-research.md` | 2026-10-31 |
| `docs/PM-03-shadow-account.md` | 2026-10-31 |
| `docs/PM-04-acceptance.md` | 2026-10-31 |
| `docs/PM-04-shadow-hardening.md` | 2026-10-31 |
| `docs/PM-MIGRATION-CHECKPOINT.md` | 2026-10-31 |

Most recent: `docs/decisions/2026-11-28-appliance-hardening.md` 2026-11-28, `docs/decisions/2026-11-28-single-owner-appliance.md` 2026-11-28, `docs/reviews/2026-11-28-appliance.md` 2026-11-28

### Python files with no textual reference (26)

The CLI is built dynamically from declarative arguments, and 205 docs reference each other loosely; a doc with no inbound reference is often a leaf acceptance record, not dead weight.

| File |
|---|
| `experiments/pydantic_wallet_health/cases.py` |
| `experiments/pydantic_wallet_health/contracts.py` |
| `experiments/pydantic_wallet_health/evaluate.py` |
| `scripts/bench_forward_paper.py` |
| `scripts/benchmark_appliance_restore.py` |
| `scripts/generate_fixtures.py` |
| `scripts/verify_appliance_faults.py` |
| `scripts/verify_appliance_journals.py` |
| `src/copytrade_pm/pm04_broker.py` |
| `src/copytrade_pm/pm04_shadow.py` |
| `src/copytrade_pm/pm_acquisition_contracts.py` |
| `src/copytrade_pm/pm_capabilities_catalog.py` |
| `src/copytrade_pm/pm_checkpoint_opportunity.py` |
| `src/copytrade_pm/pm_cwsa_chapter2_waves.py` |
| `src/copytrade_pm/pm_forward_margin.py` |
| `src/copytrade_pm/pm_forward_pm04.py` |
| `src/copytrade_pm/pm_forward_single_shot.py` |
| `src/copytrade_pm/pm_health_arguments.py` |
| `src/copytrade_pm/pm_paper_contracts.py` |
| `src/copytrade_pm/pm_private_io.py` |
| `src/copytrade_pm/pm_research_contracts.py` |
| `src/copytrade_pm/pm_roster_cli.py` |
| `src/copytrade_pm/pm_sqlite_readonly.py` |
| `src/copytrade_pm/wallet_store/catalog.py` |
| `tests/cwsa_fixture_registry.py` |
| `tests/roster_fixture.py` |

### Docs with no inbound reference (65)

Listed, not judged: a leaf acceptance record legitimately has no inbound link.

| Doc |
|---|
| `docs/COMBO2-PAPER.md` |
| `docs/CONTRACT-ACTUARY-RESEARCH-20261105.md` |
| `docs/CONTRACT-PORTFOLIO-EV-TOOL-20261105.md` |
| `docs/DASHBOARD-PHASE1.md` |
| `docs/DASHBOARD-PHASE2.md` |
| `docs/DASHBOARD-PHASE3-INDEPENDENT-AUDIT-20261107.md` |
| `docs/DASHBOARD-PHASE3.md` |
| `docs/DASHBOARD-RETIREMENT-20261108.md` |
| `docs/DOCUMENTATION-AUDIT-20261111.md` |
| `docs/E0-WALLET-REPLICA.md` |
| `docs/FOLLOWER-5M-BACKTEST-20261112.md` |
| `docs/FORWARD-PAPER-BOUNDED-SOURCE-CAMPAIGN-20261104.md` |
| `docs/FORWARD-PAPER-CCXT-TRADES-20261104.md` |
| `docs/FORWARD-PAPER-CHECKPOINT-20261104.md` |
| `docs/FORWARD-PAPER-CONTINUATION-20261104.md` |
| `docs/FORWARD-PAPER-OBSERVER-HEALTH-20261104.md` |
| `docs/FORWARD-PAPER-PUBLIC-SOURCE-SCOPE-20261104.md` |
| `docs/FORWARD-PAPER-REGISTRY-IDENTITY-20261104.md` |
| `docs/FORWARD-PAPER-SINGLE-SHOT-20261107.md` |
| `docs/GRAFANA-FAULT-AND-ROLLBACK-20261108.md` |
| `docs/GRAFANA-OPERATIONAL-READ-MODEL-20261108.md` |
| `docs/GRAFANA-PHASE1-STAGING-20261107.md` |
| `docs/GRAFANA-PHASE2-STAGING-20261108.md` |
| `docs/GRAFANA-PHASE3-ACCEPTANCE-CONTROLLER-20261108.md` |
| `docs/GRAFANA-PHASE3-EXTERNAL-AUTHORITY-CHECK-20261108.md` |
| `docs/GRAFANA-PHASE3-INDEPENDENT-AUDIT-20261108.md` |
| `docs/HISTORICAL-THREE-WALLET-COMPARISON.md` |
| `docs/ML4T-REGISTRY-EVIDENCE-AUDIT-20261105.md` |
| `docs/OFFLINE-PIT-PROCESSING-20261104.md` |
| `docs/OPERATOR-GUIDE-20261104.md` |
| `docs/OPS-CONTROL-CENTER-20261111.md` |
| `docs/P1-P14-PROSPECTIVE-RESEAL-PREFLIGHT-20261106.md` |
| `docs/PERSISTENT-OBSERVER-IMPLEMENTATION-20261106.md` |
| `docs/PERSISTENT-OBSERVER-POSTMERGE-GATES-20261106.md` |
| `docs/PM-01-replay.md` |
| `docs/PM-02-goal.md` |
| `docs/PM-02-research.md` |
| `docs/PM-MIGRATION-CHECKPOINT.md` |
| `docs/PYDANTIC-NATIVE-ENGINEERING-20261109.md` |
| `docs/PYDNATIVE-V4-SHADOW-CANARY-20261109.md` |

_…and 25 more at the same standard._

## Kept on purpose

| Path | Why it stays |
|---|---|
| `docs/PM-01-* through PM-04-*` | phase decision records; the numbers are cited by later ADRs |
| `docs/CANONICAL-5M-*` | acceptance evidence for the 5m checkpoint contract |
| `docs/FORWARD-* (20 files)` | forward-paper evaluation record; the largest doc cluster, and the most expensive to regenerate |
| `scripts/ci.sh` | the merge gate whose exact-SHA receipt AGENTS.md requires |

## Uncommitted work

8 untracked entries were left uncommitted; 65 docs have no inbound reference and are listed as review candidates only.

## Review decision — 2026-11-30: no deletions

Same four-way check as prop-production. **No candidate proved dead, so nothing was
deleted.** The raw candidate list above is left in place; this section is the
verdict.

| Candidate | Verdict | Evidence |
|---|---|---|
| `scripts/generate_fixtures.py` | keep | manual tool that regenerates `tests/fixtures/wallet_store` golden Parquet; deleting it makes those fixtures unreproducible |
| `scripts/verify_appliance_faults.py` | keep | documented rollback/recovery falsifier run by a human against a frozen snapshot; no in-repo caller is expected |
| `src/copytrade_pm/pm_capabilities_catalog.py` | keep | imported by `tests/test_roster_cli.py`; every argparse leaf must be classified through it |
| the other 23 modules | keep | reached by dotted import or symbol; the stem-only inventory missed exactly those |

**Runtime fact that decides future passes:** four systemd **user** services run
this checkout in place —
`copytrade-pm-{source,quotes,paper,health}.service`, each executing
`/home/quant/dev/copytrade-pm/.venv/bin/python -m copytrade_pm.pm_operations
appliance run <leg> … --apply` against `~/.local/share/copytrade`. A module
reachable from `pm_operations` is live even with zero importers. Check
`systemctl --user list-units` before any future deletion.

## How this was measured

`git ls-files` for the tracked set; module references resolved by dotted module
name **and** the last two path segments, excluding self-references, so a normal
import counts; docs by file stem. Static analysis cannot see dynamic dispatch,
framework registration (`conftest.py`, pytest plugins), or a caller in a sibling
repo — which is exactly why the trading repos are not purged on its verdict.
