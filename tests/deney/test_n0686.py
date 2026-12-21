from tezgah.deney.n0685 import not_0685


def test_n0686():
    assert not_0685(1) == "beklemede"
    assert not_0685(0) == "sifir"
