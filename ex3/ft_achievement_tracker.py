#!/usr/bin/env python3

# Set is one of 4 built-in data types in Python used to store
# collections of data (Tuple, and Dictionary, List).
# List est un tableau flexible, tuple est fixe, set n'accepte pas les doublons

import random

ALL_ACHIEVEMENTS = [
    "Crafting Genius",
    "Strategist",
    "World Savior",
    "Speed Runner",
    "Survivor",
    "Master Explorer",
    "Treasure Hunter",
    "Unstoppable",
    "First Steps",
    "Collector Supreme",
    "Untouchable",
    "Sharp Mind",
    "Boss Slayer",
]


def gen_player_achievements() -> set[str]:
    how_much = random.randint(1, len(ALL_ACHIEVEMENTS))
    # random.sample(sequence, length).
    picked = random.sample(ALL_ACHIEVEMENTS, how_much)
    # random.sample renvoie une list donc cast
    return set(picked)


def main() -> None:
    print("=== Achievement Tracker System ===")
    print()
    alice = gen_player_achievements()
    bob = gen_player_achievements()
    charlie = gen_player_achievements()
    dylan = gen_player_achievements()
    print(f"Player Alice: {alice}")
    print(f"Player Bob: {bob}")
    print(f"Player Charlie: {charlie}")
    print(f"Player Dylan: {dylan}")
    print()
    print("All distinct achievements: "
          f"{set.union(alice, bob, charlie, dylan)}")
    print()
    print("Common achievements: "
          f"{set.intersection(alice, bob, charlie, dylan)}")
    print()
    only_alice = alice.difference(bob, charlie, dylan)
    print(f"Only Alice has: {only_alice}")
    only_bob = bob.difference(alice, charlie, dylan)
    print(f"Only Bob has: {only_bob}")
    only_charlie = charlie.difference(alice, bob, dylan)
    print(f"Only Charlie has: {only_charlie}")
    only_dylan = dylan.difference(alice, bob, charlie)
    print(f"Only Dylan has: {only_dylan}")
    print()
    # caster en set pour pouvoir l'utiliser avec la fonct .diff
    all_set = set(ALL_ACHIEVEMENTS)
    missing_alice = all_set.difference(alice)
    print(f"Alice is missing: {missing_alice}")
    missing_bob = all_set.difference(bob)
    print(f"Bob is missing: {missing_bob}")
    missing_charlie = all_set.difference(charlie)
    print(f"Charlie is missing: {missing_charlie}")
    missing_dylan = all_set.difference(dylan)
    print(f"Dylan is missing: {missing_dylan}")
    print()


if __name__ == "__main__":
    main()
