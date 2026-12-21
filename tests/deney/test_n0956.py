from tezgah.deney.n0955 import not_0955


def test_n0956():
    assert not_0955(1) == "beklemede"
    assert not_0955(0) == "sifir"
