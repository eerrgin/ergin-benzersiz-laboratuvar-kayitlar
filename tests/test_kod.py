from tezgah.numune.kod import kod_uret


def test_sira():
    assert kod_uret("KN", 3) == "KN-00003"
