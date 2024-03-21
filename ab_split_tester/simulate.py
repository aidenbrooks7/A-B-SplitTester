from __future__ import annotations

import random
from dataclasses import dataclass
from typing import Iterable, Tuple


@dataclass
class Arm:
    name: str
    p: float  # true conversion probability


def bernoulli(p: float) -> int:
    return 1 if random.random() < p else 0


def run(arms: Iterable[Arm], impressions: int, seed: int | None = None) -> list[Tuple[str, int, int]]:
    """Simulate impressions for each arm.

    Returns a list of tuples: (arm_name, impressions, conversions)
    """
    if seed is not None:
        random.seed(seed)

    results: list[Tuple[str, int, int]] = []
    for arm in arms:
        conv = sum(bernoulli(arm.p) for _ in range(impressions))
        results.append((arm.name, impressions, conv))
    return results

