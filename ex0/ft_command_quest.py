#!/usr/bin/env python3

import sys

# sys.argv est la liste
print("=== Command Quest ===")
print("Program name:", sys.argv[0])
if len(sys.argv) < 2:
    print("No arguments provided!")
else:
    print(f"Arguments received: {len(sys.argv) - 1}")
    # Le [1:] (appelé un slice / liste[début:fin]) crée une nouvelle
    # liste qui ignore l'index 0 et garde tout le reste
    i = 1
    for arg in sys.argv[1:]:
        print(f"Argument {i}: {arg}")
        i = i + 1
print("Total arguments:", len(sys.argv))
