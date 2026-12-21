from tezgah.kalibrasyon.egrisi import egim


def test_egim():
    assert egim(0, 0, 2, 4) == 2
