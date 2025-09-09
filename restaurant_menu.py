def add(menu,item_to_add):
    if item_to_add not in menu: 
        menu.append(item_to_add)
    else:
        print(f"{item_to_add}is already in menu")
    return menu 
def remove(menu,item_to_remove):
    if item_to_remove in menu:
        menu.remove(item_to_remove)
    else:
        print(f"Error: item is not present")
    return menu 
def check(menu,item_to_check):
    if item_to_check in menu:
        print(f'Availability: "{item_to_check} is available"')
    else:
        print(f'Availability: "{item_to_check} is not available"' )
menu = ["Pizza", "Burger", "Pasta", "Salad"]
item_to_add = "Tacos"
item_to_remove = "Salad"
item_to_check = "Pizza"
updated_menu = add(menu, item_to_add)

    # 2. Remove the specified item
updated_menu = remove(updated_menu, item_to_remove)
print(f"Final updated menu: {updated_menu}")

    # Expected Output 2: Check for the specified item's availability
check(updated_menu, item_to_check)