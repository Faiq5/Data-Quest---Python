import sys


def parse_inventory(args: list[str]) -> dict[str, int]:
    inventory: dict[str, int] = {}
    for arg in args:
        parts = arg.split(':')
        if len(parts) != 2 or parts[0] == "":
            print(f"Error: Invalid input for {arg}")
            continue
        name = parts[0]
        if name in inventory:
            print(f"Redundant variable: {name}, using only the 1st occurrance")
            continue

        try:
            quantity = int(parts[1])
        except ValueError as error:
            print(f"Quantity error for '{name}': {error}")
            continue
        if quantity < 0:
            print(f"Quantity error for {name}: Cannot be Negative")
            continue
        inventory[name] = quantity
    return inventory


def analyze(inventory: dict[str, int]) -> None:
    items = list(inventory.keys())
    total = sum(inventory.values())
    print(f"\nitem list: {items}")
    print(f"Total quantity of {len(items)} items is: {total}\n")

    for name in items:
        perc = inventory[name] / total if total > 0 else 0.0
        print(f"The item {name} represents {perc:.1f} of total.")
    most = items[0]
    least = items[0]
    for item in items:
        if inventory[item] < inventory[least]:
            least = item
        if inventory[item] > inventory[most]:
            most = item

    print(f"\nThe most abundant item is: {most} with {inventory[most]} pieces")
    print(f"The least abundant item is: {least} wit {inventory[least]} pieces")


def main() -> None:
    print("=== Inventory Management System ===\n")
    print("Let's look into the inventory...\n")
    inventory = parse_inventory(sys.argv[1:])
    if len(inventory) == 0:
        print("Nothing found in the inventory")
        return
    analyze(inventory)
    print(f"\nCurrent Inventory: {inventory}\n")
    inventory.update({"Magic wand": 2})
    print(f"Updated Inventory includes: {inventory}")


if __name__ == "__main__":
    main()
