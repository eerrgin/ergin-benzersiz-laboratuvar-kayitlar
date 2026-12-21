from tezgah.deney.n0950 import not_0950


def test_n0951():
    assert not_0950(1) == "normal"
    assert not_0950(0) == "sifir"
