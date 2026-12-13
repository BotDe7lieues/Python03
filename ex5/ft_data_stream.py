#!/usr/bin/env python3

import random
import typing

names = ["bob", "dylan", "charlie", "alice"]
actions = ["run", "eat", "sleep", "move", "grab", "swim", "release"]


# les générateurs économisent de la mémoire, car ils génèrent des valeurs à la
# volée au lieu de tout stocker en mémoire.
# Comme la fonction utilise yield (et non return), son type de retour est
# signifie : « produit des tuple[str, str], ne reçoit rien par .send(),
# et ne renvoie rien à la fin »).
def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    while True:
        name = random.choice(names)
        action = random.choice(actions)
        event = (name, action)
        yield event


# tout ca C'EST DE LA MERDE
def consume_event(euh: list) -> typing.Generator[tuple[str, str], None, None]:
    ca_degage = random.choice(euh)
    print("ca degage:", ca_degage)
    return ca_degage


def main() -> None:
    print("=== Game Data Stream Processor ===")
    for _ in range(1000):
        stream = gen_event()
        print(f"Event {_}: ", end="")
        print(f"Player {next(stream)[0]} did action {next(stream)[1]}")
    euh: list = []
    print()
    for _ in range(10):
        stream = gen_event()
        # j'ai pas tout compris, pk les []]
        euh = euh + [next(stream)]
        next(stream)
    print(f"Built list of 10 events: {euh}")
    # aled
    consume_event(euh)


if __name__ == "__main__":
    main()
