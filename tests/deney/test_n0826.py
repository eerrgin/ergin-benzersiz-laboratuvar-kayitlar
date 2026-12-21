from tezgah.deney.n0825 import not_0825


def test_n0826():
    assert not_0825(1) == "beklemede"
    assert not_0825(0) == "sifir"
