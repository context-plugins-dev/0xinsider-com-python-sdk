from __future__ import annotations

from typing import TypeAlias

from ..pick_of_the_day import PickOfTheDay, PickOfTheDayDict
from ..pick_of_the_day_no_entitled_picks import PickOfTheDayNoEntitledPicks, PickOfTheDayNoEntitledPicksDict

Data0XinsiderComPickOfTheDayApi: TypeAlias = PickOfTheDay | PickOfTheDayNoEntitledPicks

Data0XinsiderComPickOfTheDayApiDict: TypeAlias = PickOfTheDayDict | PickOfTheDayNoEntitledPicksDict
