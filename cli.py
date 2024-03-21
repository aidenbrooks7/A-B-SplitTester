from __future__ import annotations

import argparse
from ab_split_tester.simulate import Arm, run
from ab_split_tester.metrics import Summary, z_score


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Tiny A/B test simulator")
    parser.add_argument("--a", type=float, required=True, help="Arm A true p")
    parser.add_argument("--b", type=float, required=True, help="Arm B true p")
    parser.add_argument("-n", "--impressions", type=int, default=1000)
    parser.add_argument("--seed", type=int, default=None)
    args = parser.parse_args(argv)

    results = run([Arm("A", args.a), Arm("B", args.b)], args.impressions, args.seed)
    a_name, a_imp, a_conv = results[0]
    b_name, b_imp, b_conv = results[1]

    a = Summary(a_imp, a_conv)
    b = Summary(b_imp, b_conv)

    z = z_score(a, b)
    print(f"{a_name}: {a_conv}/{a_imp} = {a.ctr:.4f}")
    print(f"{b_name}: {b_conv}/{b_imp} = {b.ctr:.4f}")
    print(f"z = {z:.3f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

