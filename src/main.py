from typing import List

import clone 
import uber


def format_menu(clone_menu: clone.Menu) -> uber.Menu:
    print(clone_menu)
    return 

menu = clone.Menu(
    id="3771f49e-1ceb-4620-8201-2e89a87e6ef7",
    name="Bowlywood Menu",
    categories=[
        clone.Category(
            id="c3b97817-aaf4-4e44-9f1b-900e22eaa22d",
            name="Starters ☀️",
            items=[
                clone.Item(
                    id="6eae3084-026e-492a-90c7-a1396c3b5ef4",
                    name="Pakoras",
                    price=499,
                    modifierGroups=[
                        clone.ModifierGroup(
                            id="b7a0a794-921a-4ce9-9466-655c3195626f",
                            name="Choisis tes pakoras (x4)",
                            items=[
                                clone.Item(
                                    id="570c232b-b046-4663-8206-4ce9fb9f4843",
                                    name="Pakora Poulet",
                                    price=0,
                                    modifierGroups=[]
                                ),
                                clone.Item(
                                    id="e28cfaee-0c23-477b-927f-644ddd1cf8a0",
                                    name="Pakora Agneau",
                                    price=199,
                                    modifierGroups=[]
                                )
                            ]
                        )
                    ]
                )
            ]
        ),
        clone.Category(
            id="015f41e6-7926-4926-8186-1c29f932d455",
            name="Nos Bowls Signatures 🥙",
            items=[
                clone.Item(
                    id="6609ea70-81d0-458b-9bf1-f2400dbd4143",
                    name="Bowl Agneau Korma 🐑",
                    price=1699,
                    modifierGroups=[]
                )
            ]
        )
    ]
)

def mapping_item(clone_item: clone.Item) -> uber.ItemEntity:
    return uber.ItemEntity(
        id=clone_item.id,
        type='ITEM',    
    )

def mapping_categories(clone_category: clone.Category) -> uber.Category:
    return uber.Category(
        id=clone_category.id,
        title=clone_category.name,
        entities=[mapping_item(_) for _ in clone_category.items]
    )

def get_uber_items(clone_item: clone.Item) -> List[uber.Item]:
    list_items: List[uber.Item] = [mapping_item(clone_item)]
    for grp in clone_item.modifierGroups:
        for item in grp.items:
            list_items.extend(get_uber_items(item))
    return list_items

def list_items(clone_menu: clone.Menu) -> List[uber.Item]:
    list_items: List[uber.Item] = []
    for c in clone_menu.categories:
        for i in c.items:
            list_items.extend(get_uber_items(i))
    return List(set(list_items))

def mapping_menu(clone_menu: clone.Menu) -> uber.Menu:
    items = []
    categories = [mapping_categories(_) for _ in clone_menu.categories]
    modifier_groups = []
    uber_menu = uber.Menu(
        id=clone_menu.id,
        title=clone_menu.name, 
        categories=categories,
        items=items,
        modifier_groups=modifier_groups,
    )
    return uber_menu

print(mapping_menu(bowlywood_menu))