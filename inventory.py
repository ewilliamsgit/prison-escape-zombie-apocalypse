def add_item(inventory, item):
    inventory.append(item)
    print(f"{item} has been added to your inventory")

def show_inventory(inventory):
    if inventory:
        print(f"Inventory: {inventory}")
    else:
        print("Your inventory is empty")
        
def remove_item(inventory, item):
    if item in inventory:
        inventory.remove(item)
    else:
        print("That item isn't in your inventory")