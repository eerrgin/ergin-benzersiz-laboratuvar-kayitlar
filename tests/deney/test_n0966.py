from tezgah.deney.n0965 import not_0965


def test_n0966():
    assert not_0965(1) == "beklemede"
    assert not_0965(0) == "sifir"
