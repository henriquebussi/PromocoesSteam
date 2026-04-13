from enum import Enum
from dataclasses import dataclass
from typing import Optional

class Store(Enum):
    STEAM = "steam"
    GOG = "gog"

@dataclass
class Game:
    name: str
    internal_id: str 
    steam_id: Optional[str] = None
    gog_id: Optional[str] = None
    current_price: Optional[float] = None
    historical_low: Optional[float] = None
    source_store: Optional[Store] = None