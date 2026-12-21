from tezgah.deney.n0425 import not_0425


def test_n0426():
    assert not_0425(1) == "beklemede"
    assert not_0425(0) == "sifir"
