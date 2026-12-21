from tezgah.gozlem.esik import disarida


def test_ic():
    assert not disarida(7, 0, 14)
    assert disarida(15, 0, 14)
