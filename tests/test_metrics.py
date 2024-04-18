from ab_split_tester.metrics import Summary, pooled_se, z_score


def test_ctr_and_zscore_sanity():
    a = Summary(1000, 100)
    b = Summary(1000, 120)
    assert 0.099 < a.ctr < 0.101
    assert 0.119 < b.ctr < 0.121
    z = z_score(a, b)
    assert z > 0

