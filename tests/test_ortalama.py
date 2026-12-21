from tezgah.gozlem.ortalama import ortalama


def test_bos():
    assert ortalama([]) is None
    assert ortalama([1.0, 3.0]) == 2.0
