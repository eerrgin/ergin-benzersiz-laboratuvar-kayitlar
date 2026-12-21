from tezgah.deney.n0740 import not_0740


def test_n0741():
    assert not_0740(1) == "normal"
    assert not_0740(0) == "sifir"
