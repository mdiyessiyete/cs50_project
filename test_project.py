import pytest
from project import find_item, add_item, rename_item

def test_find_item():
    inventory = [{"item_name": "Rice"}, {"item_name": "Soap"}]

    