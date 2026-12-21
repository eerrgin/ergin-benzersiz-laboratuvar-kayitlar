from tezgah.deney.n0850 import not_0850


def test_n0851():
    assert not_0850(1) == "normal"
    assert not_0850(0) == "sifir"
