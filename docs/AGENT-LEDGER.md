# Agent ledger — copytrade-pm

**2026-11-30 independent deletion audit: RETAIN; zero admissible deletions.**
This ledger is evidence, not a deletion order. Retention is based on positive use or protected historical purpose; it is not a claim that every path is deployed or scientifically qualified. A negative static result never grants deletion authority.

## Scope and reproducibility

Target source baseline: `df16e5be15c0d4ef84d222e0fe33ecaa9a87b92e`; clean before inspection. FactStore, RosterStore, CWSA observation, PM03 accounting, appliance lifecycle, capability validation and exact-SHA CI. Protected execution belongs to prop-production.
Other clean primary checkout revisions inspected: copytrade-pm `df16e5be15c0d4ef84d222e0fe33ecaa9a87b92e`, prop-production `f63707b7b55d4e630a9ea3dd55c95d0a332790f1`, trading-ops `021affcccdc3654f19caca83395a5a899abf1f95`, trading-connector `a3e7f69793df8f375535fe53ab829a9d91599cba`. The latter two are read-only. Connector provider drafts and PLAN.md gates are retained; tracked is not accepted.

Regenerate the atlas with the repository's Python 3.14 interpreter: `uv run --frozen --python 3.14 python scripts/aistudio/build_atlas.py`. To refresh the local skill without replacing global links: `PATH=$HOME/.hermes/node/bin:$PATH uv run --frozen --python 3.14 python scripts/aistudio/pack.py --skill --no-link-agents`. Older interpreter syntax support may omit docstrings; the audit used Python 3.14. The atlas and packed references are derived output, not independent inbound usage.

## Inventory

| Measure | Historical inventory | Verified audit baseline |
|---|---:|---:|
| Tracked files | 429 | 438 |
| Python files | 181 | 185 |
| Test filename patterns (test_*.py / *_test.py) | 78 | 78 |
| Other Python files (includes fixture helpers and scripts) | 103 | 107 |
| Docs under docs/ | 205 | 206 |
| Modified/untracked entries | 0 / 8 | 0 / 0 |
| Byte-identical doc duplicate groups | 0 | 0 |

Historical counts correspond to the tracked parent `fb73113^`. The earlier eight untracked path identities were not captured in that ledger. The following context commit added nine files: .repomix/REPO_ATLAS.md, .repomixignore, docs/AGENT-LEDGER.md, repomix.config.json, scripts/aistudio/aistudio_instructions.md, scripts/aistudio/aistudio_sandbox.py, scripts/aistudio/build_atlas.py, scripts/aistudio/pack.py, scripts/lib/authority.py. Eight excluding the ledger is plausible, not a verified reconstruction. No current untracked entries were found.

## Method and limits

Read-only tracked text corpus in all four primary checkouts; Python 3.14 AST parsed 492 Python files with zero parse errors. Excluded the ledger itself, generated .repomix content, symlinks, binary data and non-text suffixes. Resolved dotted/relative imports to repository-local package paths; canonical fully-qualified cross-repo packages were allowed. Each row below records a representative importing file and line, or a separately inspected manual/entry-point reason. Cross-repo distinctive-symbol matches are leads, not resolved calls; absence of an import or a symbol hit is not a negative proof. Test files themselves are not evidence of trading authorization. External callers, private scheduler configuration and root crontab not readable as this user are not exhaustively known. No data stores, journals, credentials or provider APIs were queried. No deletion requires a stronger claim about absence.

The previous 26 raw Python candidates are explicitly marked YES. 99/107 have resolved import evidence; the remainder have specific manual, subprocess, or entry-point evidence. Every row is RETAIN. This is not a transitive runtime reachability or API deprecation proof.

## Python path dispositions — full non-test-filename surface

| Path | Old candidate | Retention evidence (representative) | Cross-repo evidence / lead |
|---|---|---|---|
| `experiments/pydantic_wallet_health/cases.py` | YES | RETAIN — Import: `experiments/pydantic_wallet_health/evaluate.py:18` (1 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `experiments/pydantic_wallet_health/contracts.py` | YES | RETAIN — Import: `experiments/pydantic_wallet_health/cases.py:13` (2 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `experiments/pydantic_wallet_health/evaluate.py` | YES | RETAIN — Experiment runner in `experiments/pydantic_wallet_health/README.md`; exercised by `experiments/pydantic_wallet_health/tests/test_wallet_eval.py`. | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `scripts/aistudio/aistudio_sandbox.py` | no | RETAIN — Support file selected by `scripts/aistudio/pack.py`. | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `scripts/aistudio/build_atlas.py` | no | RETAIN — Import: `scripts/aistudio/pack.py:377` (1 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `scripts/aistudio/pack.py` | no | RETAIN — Documented generator command in `AGENTS.md`; isolated Repomix pack and skill generation. | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `scripts/bench_forward_paper.py` | YES | RETAIN — Documented benchmark in `docs/FORWARD-PAPER-SYNTHETIC-BENCHMARK-20261104.md`; `tests/test_pm_forward_benchmark.py`. | Symbol lead: `benchmark` in `trading-ops:studies/2026-11-25__multi__10k__hybrid-altcoin-short-pod-study.py`. |
| `scripts/benchmark_appliance_restore.py` | YES | RETAIN — Import: `scripts/verify_appliance_faults.py:24` (1 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `scripts/generate_fixtures.py` | YES | RETAIN — Manual golden-fixture generator; `tests/test_wallet_store.py` consumes `golden_hyperx_camel.parquet`, `golden_hyperx_snake.parquet` and sample JSON. Hardcoded checkout path: do not run during this audit. | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `scripts/lib/authority.py` | no | RETAIN — Atlas generator reads the explicit authority map in `scripts/aistudio/build_atlas.py`. | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `scripts/verify_appliance_faults.py` | YES | RETAIN — Documented recovery falsifier in `docs/AGENT-NATIVE-OPERATIONS.md`; offline snapshots only, not run here. | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `scripts/verify_appliance_journals.py` | YES | RETAIN — Offline original-vs-snapshot financial replay parity tool, last changed in `cb53ab8`; source explicitly opens original SQLite read-only and verifies candidate binding. Not run or claimed as qualified. | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/__init__.py` | no | RETAIN — Import: `scripts/verify_appliance_faults.py:25` (20 resolved sites). | Import: `trading-connector:connectors/propr/tests/test_free_trial_delta_canary.py:355` (1 sites). |
| `src/copytrade_pm/facts/__init__.py` | no | RETAIN — Import: `src/copytrade_pm/facts/bench.py:28` (10 resolved sites). | Import: `trading-ops:scripts/colab_research_run.py:32` (37 sites). |
| `src/copytrade_pm/facts/bench.py` | no | RETAIN — Import: `src/copytrade_pm/pm_facts_cli.py:241` (2 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/facts/ingest.py` | no | RETAIN — Import: `src/copytrade_pm/facts/__init__.py:43` (5 resolved sites). | Symbol lead: `FactIngestor` in `trading-ops:scripts/colab_research_run.py`. |
| `src/copytrade_pm/facts/manifest.py` | no | RETAIN — Import: `src/copytrade_pm/facts/__init__.py:26` (9 resolved sites). | Import: `trading-ops:scripts/colab_research_run.py:33` (15 sites). |
| `src/copytrade_pm/facts/migrate.py` | no | RETAIN — Import: `src/copytrade_pm/facts/__init__.py:36` (4 resolved sites). | Import: `trading-ops:studies/2026-11-24__multi__10k__liquid-major-discovery-study.py:43` (7 sites). |
| `src/copytrade_pm/facts/repair.py` | no | RETAIN — Import: `src/copytrade_pm/facts/__init__.py:42` (6 resolved sites). | Import: `trading-ops:tests/test_study_data.py:412` (1 sites). |
| `src/copytrade_pm/facts/schemas.py` | no | RETAIN — Import: `src/copytrade_pm/facts/__init__.py:44` (14 resolved sites). | Import: `trading-ops:scripts/colab_research_run.py:34` (13 sites). |
| `src/copytrade_pm/facts/sources.py` | no | RETAIN — Import: `src/copytrade_pm/facts/__init__.py:60` (7 resolved sites). | Import: `trading-ops:studies/2026-11-24__multi__10k__liquid-major-discovery-study.py:45` (7 sites). |
| `src/copytrade_pm/facts/store.py` | no | RETAIN — Import: `src/copytrade_pm/facts/__init__.py:73` (13 resolved sites). | Import: `trading-ops:tests/synthetic_facts.py:16` (2 sites). |
| `src/copytrade_pm/pm03_account.py` | no | RETAIN — Import: `scripts/bench_forward_paper.py:22` (80 resolved sites). | Import: `trading-ops:studies/historical_5m_wallet_risk.py:29` (7 sites). |
| `src/copytrade_pm/pm03_attribution.py` | no | RETAIN — Import: `src/copytrade_pm/pm03_stress.py:14` (3 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm03_cli.py` | no | RETAIN — Import: `tests/test_pm03_scenarios.py:9` (3 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm03_execution.py` | no | RETAIN — Import: `src/copytrade_pm/pm03_run.py:17` (12 resolved sites). | Import: `trading-ops:studies/historical_5m_wallet_risk.py:30` (3 sites). |
| `src/copytrade_pm/pm03_memory.py` | no | RETAIN — Import: `src/copytrade_pm/pm03_cli.py:10` (10 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm03_risk.py` | no | RETAIN — Import: `src/copytrade_pm/pm03_run.py:19` (11 resolved sites). | Import: `trading-ops:tests/test_three_engine_golden_parity.py:71` (1 sites). |
| `src/copytrade_pm/pm03_rules.py` | no | RETAIN — Import: `scripts/bench_forward_paper.py:23` (9 resolved sites). | Import: `trading-ops:tests/test_three_engine_golden_parity.py:72` (1 sites). |
| `src/copytrade_pm/pm03_run.py` | no | RETAIN — Import: `src/copytrade_pm/pm03_cli.py:11` (11 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm03_stress.py` | no | RETAIN — Import: `src/copytrade_pm/pm03_cli.py:12` (3 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm04_broker.py` | YES | RETAIN — Import: `src/copytrade_pm/pm04_shadow.py:18` (2 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm04_compare.py` | no | RETAIN — Import: `src/copytrade_pm/pm03_cli.py:58` (3 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm04_shadow.py` | YES | RETAIN — Import: `src/copytrade_pm/pm03_run.py:146` (6 resolved sites). | Symbol lead: `bootstrap` in `trading-ops:scripts/colab_research_run.py`. |
| `src/copytrade_pm/pm_acquisition_contracts.py` | YES | RETAIN — Import: `src/copytrade_pm/pm_hyperx_account_triage.py:22` (4 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_appliance.py` | no | RETAIN — Import: `scripts/verify_appliance_faults.py:25` (4 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_appliance_config.py` | no | RETAIN — Import: `scripts/benchmark_appliance_restore.py:17` (6 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_appliance_workers.py` | no | RETAIN — Import: `scripts/verify_appliance_journals.py:25` (4 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_capabilities.py` | no | RETAIN — Import: `src/copytrade_pm/pm_operations.py:281` (2 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_capabilities_catalog.py` | YES | RETAIN — Import: `src/copytrade_pm/pm_capabilities.py:11` (2 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_checkpoint_capacity.py` | no | RETAIN — Import: `src/copytrade_pm/pm_appliance_workers.py:60` (2 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_checkpoint_decision.py` | no | RETAIN — Import: `src/copytrade_pm/pm_checkpoint_paper.py:57` (2 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_checkpoint_journal.py` | no | RETAIN — Import: `scripts/benchmark_appliance_restore.py:18` (19 resolved sites). | Import: `trading-ops:studies/cwsa_native_prop10k_audit.py:22` (4 sites). |
| `src/copytrade_pm/pm_checkpoint_opportunity.py` | YES | RETAIN — Import: `src/copytrade_pm/pm_checkpoint_paper.py:69` (1 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_checkpoint_paper.py` | no | RETAIN — Import: `scripts/verify_appliance_journals.py:233` (9 resolved sites). | Import: `trading-ops:studies/native_1m_pm03_replay.py:28` (3 sites). |
| `src/copytrade_pm/pm_checkpoint_source.py` | no | RETAIN — Import: `scripts/benchmark_appliance_restore.py:19` (12 resolved sites). | Import: `trading-ops:studies/cwsa_native_prop10k_audit.py:23` (4 sites). |
| `src/copytrade_pm/pm_ci_receipt.py` | no | RETAIN — Import: `src/copytrade_pm/pm_appliance.py:801` (5 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_copy_mandate_journal.py` | no | RETAIN — Import: `src/copytrade_pm/pm_checkpoint_paper.py:71` (7 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_cwsa_chapter2_mirror.py` | no | RETAIN — Import: `src/copytrade_pm/pm_cwsa_paper.py:27` (2 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_cwsa_chapter2_release.py` | no | RETAIN — Import: `src/copytrade_pm/pm_appliance.py:276` (4 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_cwsa_chapter2_waves.py` | YES | RETAIN — Import: `src/copytrade_pm/pm_cwsa_paper.py:25` (1 resolved sites). | Symbol lead: `publication_grace_ms` in `prop-production:src/prop_production/checkpoint_fixture.py`. |
| `src/copytrade_pm/pm_cwsa_paper.py` | no | RETAIN — Import: `src/copytrade_pm/pm_appliance_config.py:91` (6 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_cwsa_paper_qualification.py` | no | RETAIN — Import: `tests/test_cwsa_chapter2_qualification.py:8` (1 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_cwsa_source_observer.py` | no | RETAIN — Import: `scripts/verify_appliance_journals.py:26` (7 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_e4_prospective.py` | no | RETAIN — Import: `src/copytrade_pm/pm_checkpoint_capacity.py:7` (7 resolved sites). | Import: `trading-connector:connectors/propr/examples/free_trial_delta_canary.py:188` (4 sites). |
| `src/copytrade_pm/pm_exposure_sizing.py` | no | RETAIN — Import: `src/copytrade_pm/pm_forward_pm04.py:54` (3 resolved sites). | Import: `trading-ops:studies/historical_5m_wallet_risk.py:31` (4 sites). |
| `src/copytrade_pm/pm_facts_cli.py` | no | RETAIN — Import: `src/copytrade_pm/pm_roster_cli.py:188` (2 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_fill_cards.py` | no | RETAIN — Import: `src/copytrade_pm/pm_fill_replay.py:572` (2 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_fill_replay.py` | no | RETAIN — Import: `src/copytrade_pm/pm_hyperx_gap_recovery.py:31` (4 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_forward_admission.py` | no | RETAIN — Import: `src/copytrade_pm/pm_forward_journal.py:467` (3 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_forward_ccxt_market.py` | no | RETAIN — Import: `src/copytrade_pm/pm_appliance_workers.py:146` (8 resolved sites). | Import: `trading-ops:tests/test_three_engine_golden_parity.py:79` (1 sites). |
| `src/copytrade_pm/pm_forward_continuous_transport.py` | no | RETAIN — Import: `src/copytrade_pm/pm_appliance_workers.py:118` (4 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_forward_journal.py` | no | RETAIN — Import: `scripts/bench_forward_paper.py:24` (39 resolved sites). | Import: `prop-production:tests/checkpoint_paper_producer.py:9` (3 sites). |
| `src/copytrade_pm/pm_forward_margin.py` | YES | RETAIN — Import: `src/copytrade_pm/pm_forward_journal.py:414` (1 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_forward_market.py` | no | RETAIN — Import: `src/copytrade_pm/pm_forward_journal.py:525` (3 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_forward_observed_paper.py` | no | RETAIN — Import: `src/copytrade_pm/pm_checkpoint_paper.py:72` (3 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_forward_paper.py` | no | RETAIN — Import: `scripts/bench_forward_paper.py:25` (13 resolved sites). | Import: `prop-production:tests/checkpoint_paper_producer.py:10` (2 sites). |
| `src/copytrade_pm/pm_forward_pm04.py` | YES | RETAIN — Import: `src/copytrade_pm/pm_forward_journal.py:455` (1 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_forward_single_shot.py` | YES | RETAIN — Import: `src/copytrade_pm/pm04_shadow.py:877` (1 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_forward_stream_journal.py` | no | RETAIN — Import: `src/copytrade_pm/pm_forward_journal.py:24` (4 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_health_arguments.py` | YES | RETAIN — Import: `src/copytrade_pm/pm_operations.py:15` (3 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_hyperx_account_triage.py` | no | RETAIN — Import: `src/copytrade_pm/wallet_health_official.py:56` (2 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_hyperx_gap_recovery.py` | no | RETAIN — Import: `src/copytrade_pm/pm_hyperx_account_triage.py:23` (2 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_hyperx_overlay_audit.py` | no | RETAIN — Import: `src/copytrade_pm/pm_fill_replay.py:545` (2 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_mandate.py` | no | RETAIN — Import: `scripts/verify_appliance_journals.py:234` (14 resolved sites). | Import: `trading-ops:tests/test_three_engine_golden_parity.py:82` (1 sites). |
| `src/copytrade_pm/pm_operations.py` | no | RETAIN — Import: `src/copytrade_pm/pm_appliance_workers.py:177` (5 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_paper_contracts.py` | YES | RETAIN — Import: `src/copytrade_pm/pm_forward_single_shot.py:18` (1 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_portfolio.py` | no | RETAIN — Import: `src/copytrade_pm/pm_research.py:28` (5 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_private_io.py` | YES | RETAIN — Import: `src/copytrade_pm/pm_cwsa_source_observer.py:57` (2 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_research.py` | no | RETAIN — Import: `src/copytrade_pm/pm_fill_replay.py:22` (4 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_research_contracts.py` | YES | RETAIN — Import: `src/copytrade_pm/pm_fill_replay.py:23` (1 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_roster_cli.py` | YES | RETAIN — Import: `src/copytrade_pm/pm_operations.py:299` (1 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_shadow.py` | no | RETAIN — Import: `src/copytrade_pm/pm_fill_replay.py:21` (5 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_source_contracts.py` | no | RETAIN — Import: `src/copytrade_pm/pm_checkpoint_journal.py:22` (8 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_source_selection.py` | no | RETAIN — Import: `scripts/verify_appliance_journals.py:28` (5 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_sources.py` | no | RETAIN — Import: `src/copytrade_pm/pm_fill_cards.py:13` (10 resolved sites). | Import: `trading-connector:connectors/propr/examples/free_trial_delta_canary.py:187` (2 sites). |
| `src/copytrade_pm/pm_sqlite_readonly.py` | YES | RETAIN — Import: `src/copytrade_pm/pm_checkpoint_source.py:22` (1 resolved sites). | Import: `trading-ops:studies/cwsa_native_prop10k_audit.py:26` (2 sites). |
| `src/copytrade_pm/pm_vike_minute.py` | no | RETAIN — Import: `src/copytrade_pm/pm_forward_journal.py:1663` (3 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/pm_wallet_replica.py` | no | RETAIN — Import: `src/copytrade_pm/pm_exposure_sizing.py:19` (3 resolved sites). | Symbol lead: `replicate` in `trading-ops:studies/pod_constructor.py`. |
| `src/copytrade_pm/pm_wire_evidence.py` | no | RETAIN — Import: `src/copytrade_pm/pm_checkpoint_journal.py:352` (7 resolved sites). | Import: `trading-ops:studies/native_1m_pm03_replay.py:32` (1 sites). |
| `src/copytrade_pm/production_export.py` | no | RETAIN — Import: `tests/test_production_export.py:6` (2 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/production_manifest.py` | no | RETAIN — Import: `src/copytrade_pm/pm_checkpoint_source.py:352` (27 resolved sites). | Import: `trading-ops:tests/test_full_pipeline_e2e.py:63` (3 sites). |
| `src/copytrade_pm/roster/__init__.py` | no | RETAIN — Import: `src/copytrade_pm/pm_roster_cli.py:25` (25 resolved sites). | Import: `trading-ops:src/trading_ops/research/allocation.py:12` (16 sites). |
| `src/copytrade_pm/roster/models.py` | no | RETAIN — Import: `src/copytrade_pm/roster/__init__.py:33` (6 resolved sites). | Symbol lead: `wallet_address` in `prop-production:src/prop_production/operator.py`. |
| `src/copytrade_pm/roster/observations.py` | no | RETAIN — Import: `scripts/verify_appliance_journals.py:29` (6 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/roster/proposals.py` | no | RETAIN — Import: `src/copytrade_pm/roster/__init__.py:53` (3 resolved sites). | Symbol lead: `ReleaseProposal` in `trading-ops:tests/test_full_pipeline_e2e.py`. |
| `src/copytrade_pm/roster/reconciler.py` | no | RETAIN — Import: `src/copytrade_pm/roster/__init__.py:59` (2 resolved sites). | Symbol lead: `reconcile_roster` in `trading-ops:src/trading_ops/__init__.py`. |
| `src/copytrade_pm/roster/sealed.py` | no | RETAIN — Import: `src/copytrade_pm/pm_cwsa_paper.py:73` (9 resolved sites). | Symbol lead: `timestamp_ms` in `prop-production:src/prop_production/bybit_gateway.py`. |
| `src/copytrade_pm/roster/store.py` | no | RETAIN — Import: `src/copytrade_pm/pm_appliance.py:277` (8 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/wallet_health_official.py` | no | RETAIN — Import: `src/copytrade_pm/pm_roster_cli.py:191` (3 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/wallet_store/__init__.py` | no | RETAIN — Import: `tests/test_facts_store.py:869` (1 resolved sites). | Import: `trading-ops:studies/historical_5m_wallet_risk.py:32` (1 sites). |
| `src/copytrade_pm/wallet_store/adapters.py` | no | RETAIN — Import: `scripts/generate_fixtures.py:9` (3 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/wallet_store/catalog.py` | YES | RETAIN — Import: `src/copytrade_pm/wallet_store/__init__.py:8` (2 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/wallet_store/schema.py` | no | RETAIN — Import: `scripts/generate_fixtures.py:10` (7 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `src/copytrade_pm/wallet_store/store.py` | no | RETAIN — Import: `scripts/generate_fixtures.py:11` (4 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `tests/cwsa_fixture_registry.py` | YES | RETAIN — Import: `tests/test_cwsa_chapter2_ingestion.py:16` (7 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |
| `tests/roster_fixture.py` | YES | RETAIN — Import: `tests/cwsa_fixture_registry.py:13` (5 resolved sites). | No representative resolved cross-import/unique-symbol lead; not proof of absence. |

## Document dispositions — all historical candidates and current leaf leads

Historical no-inbound list reconstructed from `fb73113^` by substring search of doc stems in other tracked text blobs. It reproduces 65 candidates and every previously published row in order. Current leaf check uses token boundaries and four-repository tracked corpus excluding generated outputs and ledgers; 64 current leaf leads. Differences reflect method/corpus changes, not deletion evidence. All listed documents are RETAIN; no duplicate groups or dispensable evidence proven.

| Path | Historical candidate | Current inbound reference files | Retention reason |
|---|---|---:|---|
| `docs/COMBO2-PAPER.md` | YES | 0 | RETAIN — Historical research, paper accounting, qualification or method provenance. |
| `docs/CONTRACT-ACTUARY-RESEARCH-20261105.md` | YES | 0 | RETAIN — Historical research, paper accounting, qualification or method provenance. |
| `docs/CONTRACT-PORTFOLIO-EV-TOOL-20261105.md` | YES | 0 | RETAIN — Historical research, paper accounting, qualification or method provenance. |
| `docs/DASHBOARD-PHASE1.md` | YES | 0 | RETAIN — Historical operational architecture/acceptance/rollback evidence; not an assertion of active runtime. |
| `docs/DASHBOARD-PHASE2.md` | YES | 0 | RETAIN — Historical operational architecture/acceptance/rollback evidence; not an assertion of active runtime. |
| `docs/DASHBOARD-PHASE3-INDEPENDENT-AUDIT-20261107.md` | YES | 0 | RETAIN — Historical operational architecture/acceptance/rollback evidence; not an assertion of active runtime. |
| `docs/DASHBOARD-PHASE3.md` | YES | 0 | RETAIN — Historical operational architecture/acceptance/rollback evidence; not an assertion of active runtime. |
| `docs/DASHBOARD-RETIREMENT-20261108.md` | YES | 0 | RETAIN — Historical operational architecture/acceptance/rollback evidence; not an assertion of active runtime. |
| `docs/DOCUMENTATION-AUDIT-20261111.md` | YES | 0 | RETAIN — Historical engineering/acceptance/recovery evidence; no deletion on link count. |
| `docs/E0-WALLET-REPLICA.md` | YES | 0 | RETAIN — Historical phase specification or operational guidance; preserve provenance. |
| `docs/FOLLOWER-5M-BACKTEST-20261112.md` | YES | 0 | RETAIN — Historical research, paper accounting, qualification or method provenance. |
| `docs/FORWARD-PAPER-BOUNDED-SOURCE-CAMPAIGN-20261104.md` | YES | 0 | RETAIN — Historical research, paper accounting, qualification or method provenance. |
| `docs/FORWARD-PAPER-CCXT-TRADES-20261104.md` | YES | 0 | RETAIN — Historical research, paper accounting, qualification or method provenance. |
| `docs/FORWARD-PAPER-CHECKPOINT-20261104.md` | YES | 0 | RETAIN — Historical research, paper accounting, qualification or method provenance. |
| `docs/FORWARD-PAPER-CONTINUATION-20261104.md` | YES | 0 | RETAIN — Historical research, paper accounting, qualification or method provenance. |
| `docs/FORWARD-PAPER-OBSERVER-HEALTH-20261104.md` | YES | 0 | RETAIN — Historical research, paper accounting, qualification or method provenance. |
| `docs/FORWARD-PAPER-PUBLIC-SOURCE-SCOPE-20261104.md` | YES | 0 | RETAIN — Historical research, paper accounting, qualification or method provenance. |
| `docs/FORWARD-PAPER-REGISTRY-IDENTITY-20261104.md` | YES | 0 | RETAIN — Historical research, paper accounting, qualification or method provenance. |
| `docs/FORWARD-PAPER-SINGLE-SHOT-20261107.md` | YES | 0 | RETAIN — Historical research, paper accounting, qualification or method provenance. |
| `docs/GRAFANA-FAULT-AND-ROLLBACK-20261108.md` | YES | 0 | RETAIN — Historical operational architecture/acceptance/rollback evidence; not an assertion of active runtime. |
| `docs/GRAFANA-OPERATIONAL-READ-MODEL-20261108.md` | YES | 0 | RETAIN — Historical operational architecture/acceptance/rollback evidence; not an assertion of active runtime. |
| `docs/GRAFANA-PHASE1-STAGING-20261107.md` | YES | 0 | RETAIN — Historical operational architecture/acceptance/rollback evidence; not an assertion of active runtime. |
| `docs/GRAFANA-PHASE2-STAGING-20261108.md` | YES | 0 | RETAIN — Historical operational architecture/acceptance/rollback evidence; not an assertion of active runtime. |
| `docs/GRAFANA-PHASE3-ACCEPTANCE-CONTROLLER-20261108.md` | YES | 0 | RETAIN — Historical operational architecture/acceptance/rollback evidence; not an assertion of active runtime. |
| `docs/GRAFANA-PHASE3-EXTERNAL-AUTHORITY-CHECK-20261108.md` | YES | 0 | RETAIN — Historical operational architecture/acceptance/rollback evidence; not an assertion of active runtime. |
| `docs/GRAFANA-PHASE3-INDEPENDENT-AUDIT-20261108.md` | YES | 0 | RETAIN — Historical operational architecture/acceptance/rollback evidence; not an assertion of active runtime. |
| `docs/HISTORICAL-THREE-WALLET-COMPARISON.md` | YES | 0 | RETAIN — Historical research, paper accounting, qualification or method provenance. |
| `docs/ML4T-REGISTRY-EVIDENCE-AUDIT-20261105.md` | YES | 0 | RETAIN — Historical research, paper accounting, qualification or method provenance. |
| `docs/OFFLINE-PIT-PROCESSING-20261104.md` | YES | 0 | RETAIN — Historical phase specification or operational guidance; preserve provenance. |
| `docs/OPERATOR-GUIDE-20261104.md` | YES | 0 | RETAIN — Historical phase specification or operational guidance; preserve provenance. |
| `docs/OPS-CONTROL-CENTER-20261111.md` | YES | 0 | RETAIN — Historical operational architecture/acceptance/rollback evidence; not an assertion of active runtime. |
| `docs/P1-P14-PROSPECTIVE-RESEAL-PREFLIGHT-20261106.md` | YES | 0 | RETAIN — Historical phase specification or operational guidance; preserve provenance. |
| `docs/PERSISTENT-OBSERVER-IMPLEMENTATION-20261106.md` | YES | 0 | RETAIN — Historical engineering/acceptance/recovery evidence; no deletion on link count. |
| `docs/PERSISTENT-OBSERVER-POSTMERGE-GATES-20261106.md` | YES | 0 | RETAIN — Historical engineering/acceptance/recovery evidence; no deletion on link count. |
| `docs/PM-01-replay.md` | YES | 0 | RETAIN — Historical phase specification or operational guidance; preserve provenance. |
| `docs/PM-02-goal.md` | YES | 0 | RETAIN — Historical phase specification or operational guidance; preserve provenance. |
| `docs/PM-02-research.md` | YES | 0 | RETAIN — Historical phase specification or operational guidance; preserve provenance. |
| `docs/PM-MIGRATION-CHECKPOINT.md` | YES | 0 | RETAIN — Historical engineering/acceptance/recovery evidence; no deletion on link count. |
| `docs/PYDANTIC-NATIVE-ENGINEERING-20261109.md` | YES | 0 | RETAIN — Historical engineering/acceptance/recovery evidence; no deletion on link count. |
| `docs/PYDNATIVE-V4-SHADOW-CANARY-20261109.md` | YES | 0 | RETAIN — Historical engineering/acceptance/recovery evidence; no deletion on link count. |
| `docs/PYTEST-PERFORMANCE-P1-20261114.md` | YES | 0 | RETAIN — Historical engineering/acceptance/recovery evidence; no deletion on link count. |
| `docs/Q3-TRIO-W042-W044-W028-20261102.md` | YES | 0 | RETAIN — Historical research, paper accounting, qualification or method provenance. |
| `docs/RECONCILIATION-FOLLOWUP-20261107.md` | YES | 0 | RETAIN — Historical engineering/acceptance/recovery evidence; no deletion on link count. |
| `docs/TRACK-B-SHADOW-ROLLOUT-20261111.md` | YES | 0 | RETAIN — Historical engineering/acceptance/recovery evidence; no deletion on link count. |
| `docs/TRACK-B-V2-DEPLOYMENT-ROLLBACK-20261110.md` | YES | 0 | RETAIN — Historical engineering/acceptance/recovery evidence; no deletion on link count. |
| `docs/TRACK-B-V2-IMPLEMENTATION-LEDGER-20261110.md` | YES | 0 | RETAIN — Historical engineering/acceptance/recovery evidence; no deletion on link count. |
| `docs/TRACK-C-K-RECALIBRATION-20261110.md` | YES | 0 | RETAIN — Historical research, paper accounting, qualification or method provenance. |
| `docs/TRACK-C-PIT-DEPLOY-20261110.md` | YES | 0 | RETAIN — Historical engineering/acceptance/recovery evidence; no deletion on link count. |
| `docs/TRACK-C-PIT-OCT-20261110.md` | YES | 0 | RETAIN — Historical research, paper accounting, qualification or method provenance. |
| `docs/TRADER-INTELLIGENCE-CHECKPOINT-20261102.md` | YES | 0 | RETAIN — Historical research, paper accounting, qualification or method provenance. |
| `docs/TRADER-INTELLIGENCE-ENGINEERING-ACCEPTANCE-20261103.md` | YES | 0 | RETAIN — Historical research, paper accounting, qualification or method provenance. |
| `docs/TRADER-INTELLIGENCE-INDEPENDENT-SCIENCE-AUDIT-20261105.md` | YES | 0 | RETAIN — Historical research, paper accounting, qualification or method provenance. |
| `docs/V4-FAST-POLARS-SCREENING-20261110.md` | YES | 0 | RETAIN — Historical research, paper accounting, qualification or method provenance. |
| `docs/V4-SIXTEEN-PAPER-20261109.md` | YES | 0 | RETAIN — Historical research, paper accounting, qualification or method provenance. |
| `docs/V4-SQLITE-RECOVERY-292.md` | YES | 0 | RETAIN — Historical engineering/acceptance/recovery evidence; no deletion on link count. |
| `docs/WALLET-HEALTH-TRACK-B-20261110.md` | YES | 0 | RETAIN — Historical research, paper accounting, qualification or method provenance. |
| `docs/agents/issue-tracker.md` | YES | 1 | RETAIN — Agent/issue-tracker operating guidance. |
| `docs/agents/triage-labels.md` | YES | 1 | RETAIN — Agent/issue-tracker operating guidance. |
| `docs/decisions/2026-11-04-review-at-boundaries.md` | YES | 0 | RETAIN — Durable decision history. |
| `docs/decisions/2026-11-09-v4-aligned-fast-wallet-screening.md` | YES | 0 | RETAIN — Durable decision history. |
| `docs/decisions/2026-11-10-track-b-prefect-optional-orchestration.md` | YES | 0 | RETAIN — Durable decision history. |
| `docs/research/2026-11-07-dextra-02-71-advance.md` | YES | 0 | RETAIN — Historical research hypothesis/result and selection evidence. |
| `docs/research/2026-11-07-observed-p1-paper.md` | YES | 0 | RETAIN — Historical research hypothesis/result and selection evidence. |
| `docs/research/2026-11-07-wallet-portfolio-paper-audit.md` | YES | 0 | RETAIN — Historical research hypothesis/result and selection evidence. |
| `docs/research/2026-11-10-vike-retrospective-k-oos.md` | YES | 0 | RETAIN — Historical research hypothesis/result and selection evidence. |
| `docs/reviews/2026-11-28-appliance.md` | no | 0 | RETAIN — Historical independent review evidence. |

## Runtime and verification

Four unique user services execute `copytrade_pm.pm_operations` via the primary checkout's `.venv/bin/python`. Source and paper active; quotes auto-restarting; health inactive with active waiting timer. `copytrade-cwsa-5m-source-chapter2.service` is an alias of source, not a fifth worker. No service changes performed.

Checked /etc/systemd/system and ~/.config/systemd/user service/timer definitions and drop-ins, plus user crontab and readable /etc cron files. Extracted only module and executable path references, not environment values. Four user crontab entries, none matched the four repository names. Root crontab and other undisclosed external callers remain outside the proof boundary. Preserve deployed release, runtime journals and rollback evidence.

Compatibility: prop-production pins copytrade-pm `e9aabc29b046d1a01928c2ed47d6543296a4134c` and trading-connector `9ca58be38fc469cee061b1169a9145f1ed4680e8`. Both objects exist; separate exact-pin worktrees were opened. Recommendation: retain existing pins; evaluate newer combinations in separately scoped compatibility work before considering an explicit pin change. No silent promotion.

Baseline exact-SHA receipt `df16e5be15c0d4ef84d222e0fe33ecaa9a87b92e-20261130T110207Z-377173.json` is FAIL; adversarial/build and initial binding passed; core/market and downstream gate checks failed or were not reached. This is pre-existing. Baseline isolated collections: core 598, SHA256 `97a09e26bdb532855ee03677e5db42b87c94417c09a646dcca843da2430e5138`; market 678, SHA256 `309f38dfd8798cc3d00e1be7da191c9bda4d9bb36d6b05f96f906d2d2a145162`. Digest is sorted node IDs joined by newline, no final newline. Final gate must run on the committed clean audit worktree; receipt remains external to this document.

## Retention invariant

No Python files, tests, historical evidence, ADRs, checkpoint JSON, release/acceptance reports, provider PLAN.md or drafts, compatibility manifest, CI gates, or authority-map paths deleted. No financial behavior, risk controls, credentials, HALT, journal/state, runtime configuration or pins changed. No push, deployment or trading authorization. The audit is documentation-only; final gate outputs and any external blockers must be reported separately at the exact committed SHA.
