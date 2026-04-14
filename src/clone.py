from dataclasses import dataclass

@dataclass
class ModifierGroup:
    id: str
    name: str
    items: list['Item']  # Forward reference because Item is defined below

@dataclass
class Item:
    id: str
    name: str
    price: float
    modifierGroups: list[ModifierGroup]

@dataclass
class Category:
    id: str
    name: str
    items: list[Item]

@dataclass
class Menu:
    id: str
    name: str
    categories: list[Category]