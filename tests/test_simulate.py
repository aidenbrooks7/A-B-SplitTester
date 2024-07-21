from ab_split_tester.simulate import Arm, run


def test_run_shape():
    res = run([Arm("A", 0.1), Arm("B", 0.12)], impressions=10, seed=1)
    assert len(res) == 2
    name, n, c = res[0]
    assert name == "A" and n == 10 and 0 <= c <= 10

