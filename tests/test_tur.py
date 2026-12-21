from tezgah.numune.turler import gecerli


def test_kan():
    assert gecerli("kan")
    assert not gecerli("metal")
