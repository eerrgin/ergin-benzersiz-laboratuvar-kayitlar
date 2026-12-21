from tezgah.reaktif.stok import dus
from tezgah.reaktif.lot import Lot


def test_dus():
    assert dus({"kalan_ml": 10}, 4)["kalan_ml"] == 6
    assert Lot("L", "asit", "2026-12-01", 0).bitti_mi()
