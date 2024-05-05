from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Row:
    name: str
    impressions: int
    conversions: int
    ctr: float


def format_table(rows: list[Row]) -> str:
    name_w = max(len(r.name) for r in rows)
    head = f"{'Arm'.ljust(name_w)}  Impr   Conv   CTR"
    sep = "-" * len(head)
    body = [f"{r.name.ljust(name_w)}  {r.impressions:4d}   {r.conversions:4d}  {r.ctr:5.2%}" for r in rows]
    return "\n".join([head, sep, *body])

