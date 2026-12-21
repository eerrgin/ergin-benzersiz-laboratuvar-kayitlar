from tezgah.deney.n0845 import not_0845


def test_n0846():
    assert not_0845(1) == "beklemede"
    assert not_0845(0) == "sifir"
