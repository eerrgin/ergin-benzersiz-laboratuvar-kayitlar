from tezgah.deney.n0790 import not_0790


def test_n0791():
    assert not_0790(1) == "normal"
    assert not_0790(0) == "sifir"
