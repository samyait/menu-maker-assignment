from dataclasses import dataclass
from typing import Literal

@dataclass
class ItemEntity:
    id: str
    type: Literal["ITEM"]

@dataclass
class ModifierOption:
    id: str
    type: Literal["ITEM"]

@dataclass
class ModifierGroup:
    id: str
    title: str
    modifier_options: list[ModifierOption]

@dataclass
class Item:
    id: str
    title: str
    price: float
    modifier_group_ids: list[str]

@dataclass
class Category:
    id: str
    title: str
    entities: list[ItemEntity]

@dataclass
class Menu:
    id: str
    title: str
    categories: list[Category]
    items: list[Item]
    modifier_groups: list[ModifierGroup]