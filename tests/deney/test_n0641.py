from tezgah.deney.n0640 import not_0640


def test_n0641():
    assert not_0640(1) == "normal"
    assert not_0640(0) == "sifir"
