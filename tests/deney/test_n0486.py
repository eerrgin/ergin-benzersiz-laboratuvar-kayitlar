from tezgah.deney.n0485 import not_0485


def test_n0486():
    assert not_0485(1) == "beklemede"
    assert not_0485(0) == "sifir"
