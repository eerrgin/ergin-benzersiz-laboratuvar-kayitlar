from tezgah.numune.etiket import ayir


def test_bos():
    assert ayir("a, ,b") == ["a", "b"]
