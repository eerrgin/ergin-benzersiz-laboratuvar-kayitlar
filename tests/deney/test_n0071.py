from tezgah.deney.n0070 import not_0070


def test_n0071():
    assert not_0070(1) == "normal"
    assert not_0070(0) == "sifir"
