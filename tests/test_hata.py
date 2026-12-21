from tezgah.hata import EksikAlan, TezgahHatasi


def test_hiyerarsi():
    assert issubclass(EksikAlan, TezgahHatasi)
