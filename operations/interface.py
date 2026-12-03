from typing import Any

from core.keys import ESC, ENTER
from core.sentam import Stanvor
from core.stv import lαδιmανseut, getin
from operations.tag import tαg


# -- MENU --
def set_sentam(stanvor: Stanvor, **kwargs: Any) -> bool:
    """Boolean menu to set seutαm values."""

    while True:
        lαδιmανseut(stanvor)

        tkey, char = getin(stanvor.terminal)

        if tkey == ESC:
            return False
        if tkey == ENTER:
            return True

        if not kwargs:
            stanvor.sent = tαg(tkey, char, stanvor)
            continue

        if 'upper' in kwargs:
            stanvor.sent = tαg(tkey, char, stanvor, upper=kwargs['upper'])

        if 'handlers' in kwargs:
            handlers = kwargs['handlers']
            if not isinstance(handlers, dict):
                return False
            if tkey in handlers:
                handlers[tkey]()
                return True
