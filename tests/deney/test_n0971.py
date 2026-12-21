from tezgah.deney.n0970 import not_0970


def test_n0971():
    assert not_0970(1) == "normal"
    assert not_0970(0) == "sifir"
