from tezgah.dolap.ozet import say


def test_say():
    assert say([{"tur": "kan"}, {"tur": "kan"}, {"tur": "su"}], "tur")["kan"] == 2
