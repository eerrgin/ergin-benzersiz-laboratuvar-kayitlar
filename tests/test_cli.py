from tezgah.cli import main
from tezgah.dolap.defter import Defter


def test_say(tmp_path, capsys):
    yol = tmp_path / "a.log"
    Defter(yol).ekle({"kod": "1"})
    assert main(["say", str(yol)]) == 0
    assert capsys.readouterr().out.strip() == "1"
