#!/usr/bin/env python3

import sys


def main() -> None:
    inventory: dict[str, int] = {}

    for arg in sys.argv[1:]:
        parts = arg.split(":")
        # on élimine l'élément invalide et on continue
        if len(parts) != 2:
            print(f"Error - invalid parameter '{arg}'")
            continue
        item_name = parts[0]
        if item_name in inventory:
            print(f"Redundant item '{item_name}' - discarding")
            continue
        try:
            quantity = int(parts[1])
            if quantity < 0:
                raise ValueError(f"Are you sure that you can "
                                 f"have negative ({quantity}) {item_name} ?")
            # dictionnaire en paramètres donc entre {}
            inventory.update({item_name: quantity})
        except ValueError as e:
            print(f"Quantity error for '{item_name}': {e}")
    print(f"Got inventory: {inventory}")
    print(f"Item list: {list(inventory.keys())}")
    total_qty = sum(inventory.values())
    # sinon on divisera par zero après ca declenchera une erreur
    if total_qty == 0:
        return
    print(f"Total quantity of the {len(inventory)}"
          f" items: {total_qty}")
    for item_name in inventory:
        percent = round((inventory[item_name] / total_qty) * 100, 1)
        print(f"Item {item_name} represents {percent}%")
    most_item = ""
    most_value = -1
    for item_name in inventory:
        if inventory[item_name] > most_value:
            most_value = inventory[item_name]
            most_item = item_name
    print(f"Item most abundant: {most_item} with quantity {most_value}")
    least_item = ""
    # start a la quantité d'obj + 1 pour etre plus petit que le max
    # ainsi la première condition sera tjrs vraie
    least_value = total_qty + 1
    for item_name in inventory:
        if inventory[item_name] < least_value:
            least_value = inventory[item_name]
            least_item = item_name
    print(f"Item least abundant: {least_item} with quantity {least_value}")
    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()
