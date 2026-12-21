from tezgah.gozlem.seri import seri


def test_seri():
    assert len(seri([{"kosu": "K"}, {"kosu": "D"}], "K")) == 1
