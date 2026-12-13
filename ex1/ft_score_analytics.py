#!/usr/bin/env python3

import sys


def main() -> None:
    print("=== Player Score Analytics ===")
    # créé une list "scores" de type list[int]
    scores: list[int] = []

    for arg in sys.argv[1:]:
        try:
            # Les crochets autour de int(arg) créent une toute petite liste
            # contenant uniquement ce nouveau score
            # Python colle cette mini-liste à la fin de ta liste scores
            # existante
            scores = scores + [int(arg)]
        except ValueError:
            print(f"Invalid parameter: '{arg}'")
    if len(scores) == 0:
        print("No scores provided. ", end="")
        print("Usage: python3 ft_score_analytics.py <score1> <score2> ...")
        return
    print("Scores processed:", scores)
    print("Total players:", len(scores))
    print("Total score:", sum(scores))
    print("Average score:", sum(scores) / len(scores))
    print("High score:", max(scores))
    print("Low score:", min(scores))
    print("Score range:", max(scores) - min(scores))


if __name__ == "__main__":
    main()
