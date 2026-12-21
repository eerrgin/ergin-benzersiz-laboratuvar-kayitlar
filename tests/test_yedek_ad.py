from tezgah.dolap.yedek_ad import yedek_ad


def test_ad():
    assert yedek_ad("defter.log", "2026-01-01").endswith("defter-2026-01-01.log")
