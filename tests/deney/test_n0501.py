from tezgah.deney.n0500 import not_0500


def test_n0501():
    assert not_0500(1) == "normal"
    assert not_0500(0) == "sifir"
