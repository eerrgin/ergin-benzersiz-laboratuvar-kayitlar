from tezgah.numune.cift import ciftler


def test_cift():
    assert ciftler([{"kod": "A"}, {"kod": "A"}, {"kod": "B"}]) == ["A"]
