from tezgah.dolap.defter import Defter


def test_tur(tmp_path):
    d = Defter(tmp_path / "a.log")
    d.ekle({"kod": "1"})
    assert d.oku() == [{"kod": "1"}]
