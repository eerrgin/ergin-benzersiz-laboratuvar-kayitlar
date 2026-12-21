from tezgah.deney.n0700 import not_0700


def test_n0701():
    assert not_0700(1) == "normal"
    assert not_0700(0) == "sifir"
