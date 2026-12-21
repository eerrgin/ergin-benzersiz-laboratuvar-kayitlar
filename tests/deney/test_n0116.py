from tezgah.deney.n0115 import not_0115


def test_n0116():
    assert not_0115(1) == "beklemede"
    assert not_0115(0) == "sifir"
