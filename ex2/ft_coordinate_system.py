#!/usr/bin/env python3

import math
# "Retries until a valid set of coordinates is provided"
# donc faire une boucle
# Si l'utilisateur fait une faute de frappe dès le premier essai ("abc")
# le except affiche l'erreur et la fonction se termine aussitôt
# sans renvoyer de coordonnées valides (et la suite du programme plante).
# Avec while True: : La boucle tourne à l'infini tant qu'il y a une erreur,
# et le seul moyen d'en sortir est d'atteindre la ligne return (x, y, z)
# quand les 3 nombres sont enfin valides.


def get_player_pos() -> tuple[float, float, float]:
    while True:
        coordinates = input("Enter new coordinates "
                            "as floats in format 'x,y,z': ")
        parts = coordinates.split(",")
        if len(parts) != 3:
            print("Invalid syntax")
            continue
        try:
            x = float(parts[0])
            y = float(parts[1])
            z = float(parts[2])
            return (x, y, z)
        except ValueError as e:
            print(f"Error on parameter: {e}")


def calculate_dist(coord1: tuple[float, float, float],
                   coord2: tuple[float, float, float]) -> float:
    x1, y1, z1 = coord1
    x2, y2, z2 = coord2
    return round(math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2), 4)


def ft_coordinate_system() -> None:
    print("=== Game Coordinate System ===")
    print()
    print("Get a first set of coordinates")
    parts1 = get_player_pos()
    print(f"Got a first tuple: {parts1}")
    print(f"It includes: x={parts1[0]}, y={parts1[1]}, z={parts1[2]}")
    print(f"Distance to center: {calculate_dist(parts1, (0.0, 0.0, 0.0))}")
    print()
    print("Get a second set of coordinates")
    parts2 = get_player_pos()
    print("Distance between the two sets of coordinates: "
          f"{calculate_dist(parts1, parts2)}")


if __name__ == "__main__":
    ft_coordinate_system()
