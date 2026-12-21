from tezgah.deney.n0330 import not_0330


def test_n0331():
    assert not_0330(1) == "normal"
    assert not_0330(0) == "sifir"
