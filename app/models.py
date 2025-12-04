import itertools
from dataclasses import dataclass, asdict
from typing import List

@dataclass
class Item:
    id: int
    name: str

class ItemStore:
    def __init__(self):
        self._items = []
        self._id_iter = itertools.count(1)

    def add(self, name: str) -> dict:
        item = Item(id=next(self._id_iter), name=name)
        self._items.append(item)
        return asdict(item)

    def all(self) -> List[dict]:
        return [asdict(i) for i in self._items]

    def clear(self):
        self._items.clear()
        self._id_iter = itertools.count(1)
