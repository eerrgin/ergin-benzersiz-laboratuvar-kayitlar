from tezgah.reaktif.tehlike import gecerli


def test_sinif():
    assert gecerli("yanici")
    assert not gecerli("bilinmez")
