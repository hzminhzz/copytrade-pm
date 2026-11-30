"""Sanctioned path per stage for this repo.

The atlas renders ``AUTHORITY`` as section 1: it is what a new agent reads before
choosing a module or a command. One row per stage, no row without its governing
document, and ``verified`` only when the paths in the row exist in the tree.

Anything that appears to advance the same stage but is not listed here is out of
scope for this repo. Cross-repo stages belong to the owning repo named in the row.
"""

from __future__ import annotations

from typing import TypedDict


class Row(TypedDict):
    stage: str
    command: str
    module: str
    doc: str
    verified: bool


AUTHORITY: tuple[Row, ...] = (
    {
        "stage": 'FactStore append / PIT clock',
        "command": 'copytrade-pm facts <subcommand>',
        "module": 'src/copytrade_pm/facts',
        "doc": 'docs/FACTS-STORE.md',
        "verified": True,
    },
    {
        "stage": 'RosterStore seats, leases, vetoes',
        "command": 'copytrade-pm roster <subcommand>',
        "module": 'src/copytrade_pm/roster',
        "doc": 'docs/ROSTER.md',
        "verified": True,
    },
    {
        "stage": 'CWSA observation / wallet health',
        "command": 'src/copytrade_pm/wallet_store',
        "module": 'src/copytrade_pm/wallet_store',
        "doc": 'docs/ARCHITECTURE.md',
        "verified": True,
    },
    {
        "stage": 'PM03 paper accounting',
        "command": 'copytrade-pm research / plan',
        "module": 'src/copytrade_pm',
        "doc": 'docs/PM-03-shadow-account.md',
        "verified": True,
    },
    {
        "stage": 'Appliance lifecycle (status, activate)',
        "command": 'copytrade-pm appliance status --json',
        "module": 'src/copytrade_pm/pm_appliance.py',
        "doc": 'docs/AGENT-NATIVE-OPERATIONS.md',
        "verified": True,
    },
    {
        "stage": 'Capability validation',
        "command": 'copytrade-pm capabilities validate',
        "module": 'src/copytrade_pm/pm_operations.py',
        "doc": 'AGENTS.md',
        "verified": True,
    },
    {
        "stage": 'Merge gate (clean committed candidate)',
        "command": 'bash scripts/ci.sh all',
        "module": 'scripts/ci.sh',
        "doc": 'AGENTS.md',
        "verified": True,
    },
    {
        "stage": 'Protected execution (not here)',
        "command": 'prop-production Guardian only',
        "module": 'n/a',
        "doc": 'AGENTS.md',
        "verified": False,
    },
)
