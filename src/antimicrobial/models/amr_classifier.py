"""Reference AMR susceptibility & MIC prediction interface."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class AMRModelConfig:
    """Configuration for multi-locus AMR resistance prediction."""

    num_loci: int = 256
    hidden_dim: int = 128
    num_drugs: int = 13


class AMRBaselinePredictor:
    """Lightweight reference predictor for unit & CI verification."""

    def __init__(self, config: AMRModelConfig) -> None:
        self.config = config

    def resistance_probability(self, variant_burden: float) -> float:
        """Map normalized resistance-variant burden to [0, 1] risk score."""
        return max(0.0, min(1.0, variant_burden))
