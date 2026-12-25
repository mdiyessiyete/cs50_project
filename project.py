import csv
import os
import sys

class InventoryItem():

    CATEGORIES = ["Food", "Water", "Shelter", "Hygiene", "Medicine", "Others"]

    def __init__(self, name, category, quantity, weight, value):        
        self.name = name
        self.category = category
        self.weight = weight
        self.quantity = quantity
        self.value = value

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, name):
        self._name = self.clean_name(name)

    @staticmethod
    def clean_name(name):
        name = str(name or "").strip()
        if name == "":
            raise ValueError("Item name cannot be empty.")
        return name.title()

    @property
    def category(self):
        return self._category

    @category.setter
    def category(self, category):
        self._category = self.clean_category(category)

    @staticmethod
    def clean_category(category):
        category = str(category).strip().title()

        if category not in InventoryItem.CATEGORIES:
            raise ValueError(f"Category must be one of: {', '.join(InventoryItem.CATEGORIES)}.")

        return category

    @property
    def weight(self):
        return self._weight

    @weight.setter
    def weight(self, weight):
        self._weight = self.clean_weight(weight)

    @staticmethod
    def clean_weight(weight):
        if str(weight).strip() == "":
            raise ValueError("Weight cannot be empty.")
        
        try:
            weight = float(weight)
        except ValueError:
            raise ValueError("Weight must be a number.")

        if weight <= 0:
            raise ValueError("Weight cannot be negative or zero.")

        return weight

    @property
    def quantity(self):
        return self._quantity

    @quantity.setter
    def quantity(self, quantity):
        self._quantity = self.clean_quantity(quantity)

    @staticmethod
    def clean_quantity(quantity):
        if str(quantity).strip() == "":
            raise ValueError("Quantity cannot be empty.")

        try:
            quantity = int(str(quantity))
        except ValueError:
            raise ValueError("Quantity must be a whole number.")

        if quantity <= 0:
            raise ValueError("Quantity must be a whole number greater than or equal to 0.")

        return quantity

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, value):
        self._value = self.clean_value(value)

    @staticmethod
    def clean_value(value):
        if str(value).strip() == "":
            raise ValueError("Value cannot be empty.")
        
        try:
            value = float(value)
        except ValueError:
            raise ValueError("Value must be a number.")

        if value <= 0:
            raise ValueError("Value cannot be negative or zero.")

        return value

    def to_dict(self):
        return {"item_name": self.name, "category": self.category, "quantity": self.quantity, "weight_in_kg": self.weight, "value_in_pesos": self.value}

def load_inventory(file_name):
    try:
        with open(file_name, "r", newline = "", encoding = "utf-8-sig") as file:
            reader = csv.DictReader(file)

            if reader.fieldnames is None:
                return []

            required_columns = ["item_name", "category", "quantity", "weight_in_kg", "value_in_pesos"]

            missing_columns = []
            for column in required_columns:
                if column not in reader.fieldnames:
                    missing_columns.append(column)

            if missing_columns:
                sys.exit(f"Cannot load {file_name} because of missing columns: {', '.join(missing_columns)}")

            inventory_items = []
            skipped_rows = 0
            skipped_line_numbers = []
            skipped_report = []
            
            for item in reader:        
                try:   
                    record = InventoryItem(item["item_name"], item["category"], item["quantity"], item["weight_in_kg"], item["value_in_pesos"]).to_dict()
                    if find_item(inventory_items, record["item_name"]) is not None:
                        raise ValueError("Duplicate item name")
                except (ValueError, TypeError) as error:
                    skipped_rows += 1
                    skipped_line_numbers.append(reader.line_num)
                    skipped_report.append({"line number": reader.line_num, "error": str(error), "item": item})
                    continue
                inventory_items.append(record)

            if skipped_rows > 0:
                print(f"\nNumber of Skipped Rows: {skipped_rows}")
                write_report(skipped_report)
                print("Details of skipped rows were saved to report.csv")
                print("\033[1mCritical Note: Skipped rows will be excluded when saving the file or making any changes, such as adding, updating, or removing an item. Make sure to clean up the entries in the CSV file first. Only valid and cleaned entries will be displayed when viewing the inventory list.\033[0m")

            return sorted(inventory_items, key=get_item_name)
        
    except FileNotFoundError:
        print(f"\033[1mFile not found: {file_name}. Starting with an empty inventory.\033[0m")

        return []

def write_report(skipped_report):
    with open("report.csv", "w", newline = "", encoding = "utf-8") as file:
        field_names = ["line number", "error", "item_name", "category", "quantity", "weight_in_kg", "value_in_pesos"]
        writer = csv.DictWriter(file, fieldnames = field_names, extrasaction = "ignore")
        writer.writeheader()
        for row in skipped_report:
            writer.writerow({"line number": row["line number"], "error": row["error"], **row["item"]})

def add_item(inventory, name, category, quantity, weight, value):
    if find_item(inventory, InventoryItem.clean_name(name)) is not None:
        raise ValueError("Item already exists.")
    new_item = InventoryItem(name, category, quantity, weight, value).to_dict()
    inventory.append(new_item)

def rename_item(inventory, item, new_name):
    new_name = InventoryItem.clean_name(new_name)
    existing_name = find_item(inventory, new_name)
    if existing_name is not None and existing_name is not item:
        raise ValueError(f"{new_name} already exists!")
    item["item_name"] = new_name

def update_inventory(file_name, inventory):
    item_name = valid_item_name()
    selected_item = find_item(inventory, item_name)
    category_choices = InventoryItem.CATEGORIES

    if selected_item is not None:

        print(f"\nThere is \033[1m{selected_item['item_name']}\033[0m")
        print(f"\033[1mCategory:\033[0m {selected_item['category']}")
        print(f"\033[1mQuantity:\033[0m {selected_item['quantity']}")
        print(f"\033[1mWeight in kg:\033[0m {selected_item['weight_in_kg']}")
        print(f"\033[1mValue in pesos:\033[0m {selected_item['value_in_pesos']}")

        
        print("\nWhat do you want to update?")
        print("1. Item Name")
        print("2. Category")
        print("3. Quantity")
        print("4. Weight in kg")
        print("5. Value in pesos")
        item_choice = valid_choice("\nPlease select a number: ")

        if item_choice == 1:
            new_name = valid_item_name()
            try:
                rename_item(inventory, selected_item, new_name)
            except ValueError as error:
                print(f"\n{error}")
            else:
                save_inventory(file_name, inventory)
                print("\n\033[1mNote:\033[0m Item Name updated!")
        elif item_choice == 2:
            selected_item["category"] = choose_category(category_choices)
            save_inventory(file_name, inventory)
            print("\n\033[1mNote:\033[0m Category Updated!")
        elif item_choice == 3:
            selected_item["quantity"] = valid_quantity()
            save_inventory(file_name, inventory)
            print("\n\033[1mNote:\033[0m Quantity Updated!")
        elif item_choice == 4:
            selected_item["weight_in_kg"] = valid_weight()
            save_inventory(file_name, inventory)
            print("\n\033[1mNote:\033[0m Weight Updated!")
        elif item_choice == 5:
            selected_item["value_in_pesos"] = valid_value_pesos()
            save_inventory(file_name, inventory)
            print("\n\033[1mNote:\033[0m Value in pesos Updated!")
        else:
            print("Outside of choices")
    else:
        print(f"\n\033[1m{item_name}\033[0m not found!")
        print("Adding a new inventory item. Please fill in all the necessary fields.\n")
        category = choose_category(category_choices)
        quantity = valid_quantity()
        weight_in_kg = valid_weight()
        value_in_pesos = valid_value_pesos()
        add_item(inventory, item_name, category, quantity, weight_in_kg, value_in_pesos)
        save_inventory(file_name, inventory)
        print(f"\n\033[1m{item_name}\033[0m added to the inventory!")

    inventory.sort(key = get_item_name)
    return inventory

def remove_item(file_name, inventory):
    if not inventory:
        print("No Entries")
        return
    item_name = valid_item_name()
    selected_item = find_item(inventory, item_name)
    if selected_item is None:
        print(f"\033[1m{item_name}\033[0m is not found!")
        print("Returning to the Inventory Management Menu.")
    else:
        if valid_boolean(f"Remove {selected_item['item_name']}? y/n: "):
            inventory.remove(selected_item)
            save_inventory(file_name, inventory)
            print(f"{selected_item['item_name']} removed!")
        else:
            print("Removal Cancelled!")

def get_item_name(item):
    return item["item_name"].lower()

def find_item(inventory, item_name):
    for item in inventory:
        if item["item_name"].lower() == item_name.lower():
            return item
    return None

def save_inventory(file_name, inventory):
    with open(file_name, "w", newline = "", encoding = "utf-8") as file:
        writer = csv.DictWriter(file, fieldnames = ["item_name", "category", "quantity", "weight_in_kg", "value_in_pesos"])
        writer.writeheader()
        writer.writerows(inventory)

def valid_boolean(prompt):
    while True:
        choice = input(prompt).strip().lower()
        if choice in ("y", "yes"):
            return True
        if choice in ("n", "no"):
            return False
        print("Please enter y or n.")

def valid_choice(prompt):
    while True:
        choice = input(prompt).strip()
        if choice.isdecimal():
            return int(choice)
        print("Please choose a valid option.")

def valid_item_name():
    while True:
        try:
            return InventoryItem.clean_name(input("Item Name: "))
        except ValueError as error:
            print(f"\n\033[1mNote:\033[0m {error}\n")

def choose_category(category_choices):
    print("\nList of Categories")
    for number, category in enumerate(category_choices, start = 1):
        print(f"[{number}]  {category}")

    while True:
        selected_number = valid_choice("Please select a number: ")
        if 1 <= selected_number <= len(category_choices):
            return category_choices[selected_number - 1]
        print("Please choose a number from the list.")

def valid_quantity():
    while True:
        try:
            return InventoryItem.clean_quantity(input("Quantity: "))
        except ValueError as error:
            print(f"\n\033[1mNote:\033[0m {error}\n")

def valid_weight():
    while True:
        try:
            return InventoryItem.clean_weight(input("Weight in kg: "))
        except ValueError as error:
            print(f"\n\033[1mNote:\033[0m {error}\n")

def valid_value_pesos():
    while True:
        try:
            return InventoryItem.clean_value(input("Value in pesos: "))
        except ValueError as error:
            print(f"\n\033[1mNote:\033[0m {error}\n")

def show_menu():
    print("\nInventory Management Menu:")
    print("\n1. View Inventory")
    print("2. Add/Update Inventory")
    print("3. Remove item")
    print("0. Exit")

def inventory_menu(file_name="inventory_test_data_10000.csv"):

    # load the inventory from the CSV file
    inventory = load_inventory(file_name)

    # asks the actions of the user
    while True:
        show_menu()
        choice = valid_choice("\nChoose option: ")

        # show inventory in table format
        if choice == 1:
            if not os.path.exists(file_name):
                # displays the message if no file is found
                print(f"\nView Inventory is not available because {file_name} was not found.")
            if not inventory:
                # displays the message when there are no entries in the inventory or it doesn't exist yet
                print("There are no entries in the inventory because it either does not exist yet or the existing file contains no entries.")
            else:

                    # individual column width calculation for the table
                    buffer_column_width = 5
                    item_col_width = max(len("Item"), max(len(item['item_name']) for item in inventory)) + buffer_column_width
                    cat_col_width = max(len("Category"), max(len(item['category']) for item in inventory)) + buffer_column_width
                    qty_col_width = max(len("Quantity"), max(len(str(item['quantity'])) for item in inventory)) + buffer_column_width
                    kg_col_width = max(len("kg each"), max(len(str(item['weight_in_kg'])) for item in inventory)) + buffer_column_width
                    value_col_width = max(len("Value (P)"), max(len(f"{item['value_in_pesos']:,.2f}") for item in inventory)) + buffer_column_width

                    # total table width
                    table_width = len(f"{'Item':<{item_col_width}}{'Category':<{cat_col_width}}{'Quantity':>{qty_col_width}}{'kg each':>{kg_col_width}}{'Value (P)':>{value_col_width}}")

                    # Table of Inventory
                    # display the inventory in table format
                    print(f"\n{' CURRENT STOCK ':-^{table_width}}")
                    # header of the table
                    print(f"{'Item':<{item_col_width}}{'Category':<{cat_col_width}}{'Quantity':>{qty_col_width}}{'kg each':>{kg_col_width}}{'Value (P)':>{value_col_width}}")
                    print(f"{'-':-^{table_width}}")
                    # display each item in the inventory to the table
                    for item in inventory:
                        print(f"{item['item_name']:<{item_col_width}}{item['category']:<{cat_col_width}}{item['quantity']:>{qty_col_width},d}{item['weight_in_kg']:>{kg_col_width},.2f}{item['value_in_pesos']:>{value_col_width},.2f}")
                    # end of the table
                    print(f"{' END OF LIST ':-^{table_width}}")

        # add or update an item in the inventory
        elif choice == 2:
           print("\n---Updating Inventory---")
           inventory = update_inventory(file_name, inventory)

        # removing an item from the inventory
        elif choice == 3:
            print("\n---Removing an Item---")
            print("Type the item that you want to remove\n")
            remove_item(file_name, inventory)

        # returns to the main menu
        elif choice == 0:
            print("Thank you for using!\n")
            return

        # displays out of bound message
        else:
            print("\033[1mNote:\033[0m Outside of choices. Returning to Inventory Management Menu.")

def main():
    inventory_menu()
        
if __name__ == "__main__":
    main()