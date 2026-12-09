# Lab 05: Rolodex Contact Manager

rolodex = {}


def add_card():
    while True:
        name = input("\nEnter contact name: ").strip()
        if not name:
            print("Contact name cannot be empty.")
            continue
        if name in rolodex:
            print("'{}' already exists in your Rolodex.".format(name))
            existing = input("Is this the existing person (overwrite their card)? (y/n): ").strip().lower()
            if existing == 'y':
                print("Overwriting card for '{}'.".format(name))
                break
            else:
                print("Please enter a unique name for the new contact.")
        else:
            break

    details = []
    print("Enter details for '{}' one at a time (e.g. 'Phone: 800-123-4567'). Type 'done' when finished.".format(name))
    while True:
        entry = input("  Detail (or 'done'): ").strip()
        if entry.lower() == 'done':
            break
        if entry:
            details.append(entry)

    rolodex[name] = details
    print("Saved card for '{}' with {} detail(s).".format(name, len(details)))


def edit_card():
    if not rolodex:
        print("\nYour Rolodex is empty.")
        return

    print("\nContacts:")
    for contact in rolodex:
        print("  - {}".format(contact))

    name = input("Enter the exact name of the contact to edit: ").strip()
    if name not in rolodex:
        print("Contact '{}' not found.".format(name))
        return

    while True:
        print("\nEditing '{}' — current details:".format(name))
        if rolodex[name]:
            for idx, item in enumerate(rolodex[name], start=1):
                print("  {}. {}".format(idx, item))
        else:
            print("  (no details yet)")

        action = input("Choose: (a)dd detail, (d)elete detail, (b)ack to menu: ").strip().lower()
        if action == 'a':
            new_detail = input("Enter new detail: ").strip()
            if new_detail:
                rolodex[name].append(new_detail)
                print("Detail added.")
        elif action == 'd':
            if not rolodex[name]:
                print("No details to delete.")
                continue
            raw = input("Enter the number of the detail to delete: ").strip()
            if raw.isdigit() and 1 <= int(raw) <= len(rolodex[name]):
                removed = rolodex[name].pop(int(raw) - 1)
                print("Deleted '{}'.".format(removed))
            else:
                print("Invalid detail number.")
        elif action == 'b':
            break
        else:
            print("Invalid option.")


def delete_card():
    if not rolodex:
        print("\nYour Rolodex is empty.")
        return

    print("\nContacts:")
    for contact in rolodex:
        print("  - {}".format(contact))

    name = input("Enter the exact name of the contact to delete: ").strip()
    if name in rolodex:
        del rolodex[name]
        print("Deleted '{}' from your Rolodex.".format(name))
    else:
        print("Contact '{}' not found.".format(name))


def print_stack():
    if not rolodex:
        print("\nYour Rolodex is empty.")
        return

    print("\nRolodex Stack ({} contact(s)):".format(len(rolodex)))
    for contact in rolodex:
        print("  - {}".format(contact))

    see = input("\nWould you like to view details for any contact? (y/n): ").strip().lower()
    while see == 'y':
        name = input("Enter contact name to view: ").strip()
        if name in rolodex:
            print("\n  [{}]".format(name))
            if rolodex[name]:
                for item in rolodex[name]:
                    print("    * {}".format(item))
            else:
                print("    (no details stored)")
        else:
            print("Contact '{}' not found.".format(name))
        see = input("\nView another contact? (y/n): ").strip().lower()


print("Welcome to the Digital Rolodex.")
while True:
    print("\n--- Rolodex Menu ---")
    print("1. Create a new card")
    print("2. Edit a card")
    print("3. Delete a card")
    print("4. Print the stack of cards")
    print("5. Quit")

    choice = input("Select an option (1-5): ").strip()
    if choice == '1':
        add_card()
    elif choice == '2':
        edit_card()
    elif choice == '3':
        delete_card()
    elif choice == '4':
        print_stack()
    elif choice == '5':
        print("Closing Rolodex. Goodbye.")
        break
    else:
        print("Invalid selection. Enter a number from 1 to 5.")
