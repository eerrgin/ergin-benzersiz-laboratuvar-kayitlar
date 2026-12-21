import pytest
from tezgah.numune.kontrol import kontrol
from tezgah.hata import EksikAlan


def test_bos():
    with pytest.raises(EksikAlan):
        kontrol("", "kan")
