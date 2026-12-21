from tezgah.deney.n0505 import not_0505


def test_n0506():
    assert not_0505(1) == "beklemede"
    assert not_0505(0) == "sifir"
