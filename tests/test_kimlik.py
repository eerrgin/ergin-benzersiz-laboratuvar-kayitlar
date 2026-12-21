from tezgah.kimlik import yeni


def test_uzunluk():
    assert len(yeni()) == 16
