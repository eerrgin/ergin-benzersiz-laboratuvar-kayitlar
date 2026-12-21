from tezgah.deney.n0890 import not_0890


def test_n0891():
    assert not_0890(1) == "normal"
    assert not_0890(0) == "sifir"
