# Lab 03: Grocery Shopping List Manager

# Intro
grocery_list = []
print("Welcome to the Grocery Shopping List Manager.")

first_item = input("Enter your first grocery item: ").strip()
while not first_item:
    first_item = input("Item cannot be empty. Enter your first grocery item: ").strip()
grocery_list.append(first_item)

print("Your grocery list currently has 1 item: {}".format(grocery_list))
print("Tip: When adding items from the menu, you may enter one item or multiple comma-separated items (e.g. apple, soda, napkins).")

# Main loop
while True:
    print("\nMenu: 1) Add items, 2) Remove item (purchased), 3) Print list, 4) Exit")
    choice = input("Select an option (1-4): ").strip()

    if choice == '1':
        raw = input("Enter item(s) to add (comma-separated for multiple): ")
        new_items = [item.strip() for item in raw.split(',') if item.strip()]
        if new_items:
            grocery_list.extend(new_items)
        else:
            print("No valid items entered.")
        print("There are now {} items in the list.".format(len(grocery_list)))

    elif choice == '2':
        if not grocery_list:
            print("The grocery list is empty; nothing to remove.")
            continue
        for idx, item in enumerate(grocery_list, start=1):
            print("  {}. {}".format(idx, item))
        raw_idx = input("Enter the number of the item to remove: ").strip()
        if raw_idx.isdigit() and 1 <= int(raw_idx) <= len(grocery_list):
            removed = grocery_list.pop(int(raw_idx) - 1)
            print("Removed '{}'.".format(removed))
        else:
            print("Invalid item number.")
        print("There are now {} items in the list.".format(len(grocery_list)))

    elif choice == '3':
        print("There are {} items in the list:".format(len(grocery_list)))
        for idx, item in enumerate(grocery_list, start=1):
            print("  {}. {}".format(idx, item))

    elif choice == '4':
        print("Happy shopping. Goodbye.")
        break

    else:
        print("Invalid option. Choose 1, 2, 3, or 4.")
