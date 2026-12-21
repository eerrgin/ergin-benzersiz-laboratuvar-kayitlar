from tezgah.gozlem.sirala import sirala


def test_sirala():
    rows = [{"an": "b"}, {"an": "a"}]
    assert sirala(rows)[0]["an"] == "a"
