from tezgah.reaktif.son_kullanma import gecmis


def test_gecmis():
    assert gecmis("2020-01-01", "2026-01-01")
