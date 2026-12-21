from tezgah.kalibrasyon.tolerans import kabul
from tezgah.kalibrasyon.kart import Kalibrasyon


def test_kabul():
    assert kabul(100, 101, 2)
    assert Kalibrasyon("S", "std", 10, 12, "t").fark() == 2
