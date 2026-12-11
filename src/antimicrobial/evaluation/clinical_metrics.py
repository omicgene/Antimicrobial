"""FDA/CLSI-aligned diagnostic metrics for AMR prediction."""

from __future__ import annotations


def very_major_error_rate(preds: list[int], labels: list[int]) -> float:
    """Compute Very Major Error (false-susceptible among true-resistant isolates)."""
    true_r = [(p, y) for p, y in zip(preds, labels, strict=True) if y == 1]
    if not true_r:
        return 0.0
    false_s = sum(1 for p, _ in true_r if p == 0)
    return false_s / len(true_r)
