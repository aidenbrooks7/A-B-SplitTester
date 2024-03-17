from __future__ import annotations

from dataclasses import dataclass
from math import sqrt


@dataclass
class Summary:
    impressions: int
    conversions: int

    @property
    def ctr(self) -> float:
        if self.impressions == 0:
            return 0.0
        return self.conversions / self.impressions


def pooled_se(a: Summary, b: Summary) -> float:
    # Standard error for difference in proportions
    p1, p2 = a.ctr, b.ctr
    n1, n2 = a.impressions, b.impressions
    if n1 == 0 or n2 == 0:
        return 0.0
    return sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)


def z_score(a: Summary, b: Summary) -> float:
    se = pooled_se(a, b)
    if se == 0:
        return 0.0
    return (b.ctr - a.ctr) / se

