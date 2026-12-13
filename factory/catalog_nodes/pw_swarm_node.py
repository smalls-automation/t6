"""Catalog node: pw_swarm_node — Custom Git-backed action node"""

from __future__ import annotations
from typing import Any


class _NodeRunner:
    name = "pw_swarm_node"
    reads = ["branch"]
    writes = ["gate_passed"]

    async def run(self, state: dict[str, Any]) -> dict[str, Any]:
        params = state.get("params") or {}
        _ = params
        return {
            "gate_passed": True,
        }


NODE_IMPL = _NodeRunner()
