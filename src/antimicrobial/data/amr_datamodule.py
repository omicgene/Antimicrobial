"""Contracts for bacterial/mycobacterial WGS isolates and MIC phenotypes."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class IsolateRecord:
    """Whole-genome isolate paired with antimicrobial susceptibility label."""

    isolate_id: str
    species: str
    drug: str
    phenotype: str  # "R" | "S" | "I"
    mic_mg_l: float | None = None
    lineage: str = "unknown"
