import pytest
from project import find_item, add_item, rename_item, get_item_name, load_inventory, save_inventory, valid_boolean, valid_choice, valid_quantity, valid_weight, valid_item_name, valid_value_pesos

def test_find_item():
    inventory = [{"item_name": "Rice"}, {"item_name": "Soap"}]

    assert find_item(inventory, "Rice") == {"item_name": "Rice"}
    assert find_item(inventory, "sOaP") == {"item_name": "Soap"}
    assert find_item(inventory, "Water") is None
    assert find_item([], "Rice") is None

def test_add_item():
    inventory = []

    add_item(inventory, "rice", "food", "2", "5", "300")
    assert inventory == [{"item_name": "Rice", "category": "Food", "quantity": 2, "weight_in_kg": 5.0, "value_in_pesos": 300.0}]

    with pytest.raises(ValueError):
        add_item(inventory, "RICE", "food", "1", "1", "1")

    with pytest.raises(ValueError):
        add_item(inventory, "Soap", "hygiene", "0", "0", "20")

    assert len(inventory) == 1

def test_rename_item():
    inventory = [{"item_name": "Rice"}, {"item_name": "Soap"}]

    rename_item(inventory, inventory[1], "shampoo")
    assert inventory[1]["item_name"] == "Shampoo"

    with pytest.raises(ValueError):
        rename_item(inventory, inventory[1], "rice")

    with pytest.raises(ValueError):
        rename_item(inventory, inventory[1], " ")

    assert inventory[1]["item_name"] == "Shampoo"

def test_get_item_name():
    assert get_item_name({"item_name": "RiCe"}) == "rice"

def test_save_inventory(tmp_path):
    file_name = tmp_path / "items.csv"

    inventory = [{"item_name": "Rice", "category": "Food", "quantity": 2, "weight_in_kg": 5.0, "value_in_pesos": 300.0}]

    save_inventory(file_name, inventory)
    assert load_inventory(file_name) == inventory

def test_valid_boolean(monkeypatch):
    answers = iter(["maybe", "YES", "n"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(answers))

    assert valid_boolean("Continue? ") is True
    assert valid_boolean("Continue? ") is False

def test_valid_choice(monkeypatch):
    answers = iter(["abc", "-1", "3"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(answers))

    assert valid_choice("Choose: ") == 3

def test_valid_quantity(monkeypatch):
    answers = iter(["", "2.5", "0", "4"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(answers))

    assert valid_quantity() == 4

def test_valid_weight(monkeypatch):
    answers = iter(["", "2.5", "0", "4"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(answers))

    assert valid_weight() == 2.5

def test_valid_value_in_pesos(monkeypatch):
    answers = iter(["", "2.5", "0", "4"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(answers))

    assert valid_value_pesos() == 2.5

def test_valid_item_name(monkeypatch):
    answers = iter([" ", "", "Apple", "4"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(answers))

    assert valid_item_name() == "Apple"