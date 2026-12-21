from tezgah.deney.n0805 import not_0805


def test_n0806():
    assert not_0805(1) == "beklemede"
    assert not_0805(0) == "sifir"
