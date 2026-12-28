# INVENTORY MANAGEMENT SYSTEM
#### Video Demo:  https://youtu.be/20z8h6E1iqo
#### Description:

This program is an inventory management tool designed for people who handle data entry and inventory processing for businesses and other institutions. It allows users to load raw CSV files, check them for invalid or duplicate entries, and view, add, update, and remove items. The cleaned CSV file can then be used for further analysis. It can also serve as a useful tool for developers building applications with inventory data.

## Features
- **View Inventory:** Displays all items in a table, sorted by name.
- **Add Items:** Entering a name that doesn't yet exist creates a new item.
- **Update Items:** Entering an existing name allows you to modify its name, category, quantity, weight, or value.
- **Remove Items:** Deletes an item after confirmation.
- **Input Checking:** Rejects empty names and numbers that are zero, negative, or invalid.
- **Skipped Row Report:** Skips invalid or duplicate CSV rows and records them in report.csv.


## How to Run
pip install -r requirements.txt<br>
python project.py <br>
pytest test_project.py

## Files
- project.py: the main program, InventoryItem class that validates item data, and the functions for loading, saving, viewing, adding, updating, nad removing items.
- test_project.py: pytests check finding, adding and renaming items, 
- requirements.txt: pytest
- inventory_items.csv: stores the items
- report.csv: created when rows are skipped during loading. It records the line number, the error, and the original data.

## Design Choices
Why CSV? CSV files are simple to read and edit. They can also be opened in spreadsheet programs such as Excel which makes the data easy to work with.

Why a class and dictionaries? The InventoryItem class represents each item as an object and keeps the validation rules in one place. Once an item passes validation, it is converted into a dictionary which allows values to be accessed by name and written directly to the CSV file.

Why skip bad rows? One bad row should not stop the entire program from running. Valid rows can still be loaded while skipped rows are recorded in report.csv so users can correct them and add them back to the inventory.

## Limitations
- Only CSV files are supported. Excel files must be saved in CSV format first.
- The program always uses a file named inventory_items.csv.
- Skipped rows are excluded from the inventory file the next time it is saved.
- report.csv is overwritten whenever bad rows are found again.
- Extra columns in the CSV are not preserved when saving.
- Item names are converted to title case when loaded or entered. For example, a name like "USB cable" becomes "Usb Cable".