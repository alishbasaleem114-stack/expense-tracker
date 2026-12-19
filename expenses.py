import json, os

FILE_NAME = "expenses.json"

def get_expenses():
    if not os.path.exists(FILE_NAME):
        return []
    try:
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    except:
        return []

def save_expenses(items):
    with open(FILE_NAME, "w") as f:
        json.dump(items, f, indent=2)

def add_item(name, price):
    items = get_expenses()
    items.append({"name": name, "price": float(price)})
    save_expenses(items)
    print("saved:", name)

def show_list():
    items = get_expenses()
    total = 0
    for idx, row in enumerate(items, 1):
        print(f"{idx}) {row['name']} -> {row['price']}")
        total += row["price"]
    print("Total =", total)

add_item("Lunch", 450)
show_list()