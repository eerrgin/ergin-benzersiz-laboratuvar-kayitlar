from tezgah.deney.n0660 import not_0660


def test_n0661():
    assert not_0660(1) == "normal"
    assert not_0660(0) == "sifir"
