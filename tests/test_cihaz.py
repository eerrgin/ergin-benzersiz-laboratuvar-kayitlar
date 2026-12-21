from tezgah.cihaz.kart import Cihaz
from tezgah.cihaz.bakim import bakima_al


def test_bakim():
    kart = {"kod": "S1", "durum": "hazir"}
    assert bakima_al(kart, "lamba")["durum"] == "bakim"
    assert Cihaz("S1", "spektro").hazir_mi()
