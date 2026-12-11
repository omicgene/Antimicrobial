"""Deterministic seeding and experiment provenance helpers."""

from __future__ import annotations

import os
import random


def set_deterministic_seed(seed: int = 42) -> None:
    """Set deterministic seeds across Python stdlib and available ML backends."""
    os.environ["PYTHONHASHSEED"] = str(seed)
    random.seed(seed)
    try:
        import numpy as np

        np.random.seed(seed)
    except ImportError:
        pass
    try:
        import torch

        torch.manual_seed(seed)
        if torch.cuda.is_available():
            torch.cuda.manual_seed_all(seed)
    except ImportError:
        pass
