from tezgah.deney.n0220 import not_0220


def test_n0221():
    assert not_0220(1) == "normal"
    assert not_0220(0) == "sifir"
