import random


ACHIEVEMENTS = ["Adaptive Expert", "Craft Master", "Big Guy",
                "Player of the Year", "Home boy", "Critical Solver",
                "Strategic Genius", "Trump Card", "Hidden Gem",
                "Treasure of the World", "Path Finder", "GOAT"]


def gen_player_achievements() -> set[str]:
    count = random.randint(6, 9)
    return set(random.sample(ACHIEVEMENTS, count))


def main() -> None:
    print("=== Welcome to the Achievement Tracker ===\n")
    players = {
        name: gen_player_achievements()
        for name in ["Jacob", "Philips", "Arthur", "Pod"]
    }
    i = 1
    for name in players.keys():
        print(f"Player {i} is: {name}")
        i = i + 1
    print("\n")
    for name, owned in players.items():
        print(f"{name}'s Achievements: {owned}")
    print("\n")

    distinct: set[str] = set()
    common = set(ACHIEVEMENTS)
    for owned in players.values():
        distinct = distinct.union(owned)
        common = common.intersection(owned)
    print(f">>>All distinct Achievements are: {distinct}")
    print(f">>>Common Achievements are: {common}\n")

    for name, owned in players.items():
        others: set[str] = set()
        for other_name, other_owned in players.items():
            if other_name != name:
                others = others.union(other_owned)
        print(f"Only {name} has: {owned.difference(others)}")

    print("\n")

    for name, owned in players.items():
        missing = set(ACHIEVEMENTS).difference(owned)
        print(f"{name} is missing: {missing}")


if __name__ == "__main__":
    main()
