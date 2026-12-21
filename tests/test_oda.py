from tezgah.cihaz.oda import grupla


def test_grup():
    assert grupla([{"oda": "A", "kod": "1"}, {"oda": "A", "kod": "2"}])["A"] == ["1", "2"]
