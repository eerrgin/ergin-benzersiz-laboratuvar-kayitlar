from tezgah.rapor.satir import satir
from tezgah.rapor.blok import blok


def test_satir():
    assert "ph" in satir("N1", "ph", 7.1, "pH")
    assert blok(["a", "b"]) == "a\nb"
