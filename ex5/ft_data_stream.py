#!/usr/bin/env python3

import random
import typing

names = ["bob", "dylan", "charlie", "alice"]
actions = ["run", "eat", "sleep", "move", "grab", "swim", "release", "climb"]


# les générateurs économisent de la mémoire, car ils génèrent des valeurs à la
# volée au lieu de tout stocker en mémoire.
# Comme la fonction utilise yield (et non return), son type de retour est
# typing.Generator[YieldType, SendType, ReturnType]
def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    while True:
        name = random.choice(names)
        action = random.choice(actions)
        event = (name, action)
        yield event


def consume_event(
        euh: list[tuple[str, str]],
) -> typing.Generator[tuple[str, str], None, None]:
    while len(euh) > 0:
        bye_bye = random.choice(euh)
        euh.remove(bye_bye)
        yield bye_bye


def main() -> None:
    print("=== Game Data Stream Processor ===")
    # En Python, dès qu'une fonction contient yield, appeler gen_event()
    # n'exécute pas le corps de la fonction. Elle rend un objet "en pause
    # au point de départ."

    # gen_event() ne retourne pas directement le premier tuple
    # il retourne l'objet générateur (<generator object gen_event at 0x...>)
    # C'est une structure en mémoire qui contient le contexte d'exécution:
    # où l'exécution s'est arrêtée, les valeurs actuelles des var locales
    # (pas comme avec un return qui termine la fonction et del les var loc.)
    stream = gen_event()
    print(f"Stream has been initialised: {stream}")
    for _ in range(1000):
        event = next(stream)
        print(f"Event {_}: ", end="")
        # next va demander de run jusqu'au prochain yield
        print(f"Player {event[0]} did action {event[1]}")
    euh: list[tuple[str, str]] = []
    print()
    for _ in range(10):
        # l'opérateur + entre deux listes concatène deux listes
        # next(stream) donne un tuple. En ajoutant des crochets, je créé une
        # petite list d'un seul éléments. J'aurais pu utiliser .append aussi
        euh = euh + [next(stream)]
    print(f"Built list of 10 events: {euh}")
    stream2 = consume_event(euh)
    # tant que next(stream2) produit un yield sans lever StopIteration
    # avec ma boucle for, pas besoin d'appeler next ;)
    for x in stream2:
        print("Got event from list: ", x)
        print("Remains in list: ", euh)


if __name__ == "__main__":
    main()
