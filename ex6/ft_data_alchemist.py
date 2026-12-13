#!/usr/bin/env python3

import random

print("=== Game Data Alchemist ===")
print()
mix_list: list[str] = [
    "Alice",
    "bob",
    "Charlie",
    "dylan",
    "Emma",
    "Gregory",
    "john",
    "kevin",
    "Liam"
]

print("Initial list of players: ", mix_list)
# ci-dessous ce que j'ai fait d'instinct, ci-après une comprehension list
# cap_list: list[str] = []
# for x in mix_list:
#     new = x.capitalize()
#     cap_list.append(new)

# newlist = [expression for item in iterable if condition == True]
cap_list = [x.capitalize() for x in mix_list]
print("New list with all names capitalized: ", cap_list)
sorted_list: list[str] = [x for x in mix_list if x == x.capitalize()]
print("New list of capitalized names only: ", sorted_list)
score_dict: dict[str, int] = {name: random.randint(1, 1000)
                              for name in cap_list}
print("Score dict: ", score_dict)
average: float = round(sum(score_dict.values()) / len(score_dict), 2)
print(f"Score average is {average}")
# compliqué mdr
# le mot for sépare ce qu'on fabrique de ce qui fournit les données
high_scores: dict[str, int] = {name: score for name,
                               score in score_dict.items() if score > average}
print("High score: ", high_scores)
