import random
from typing import Generator


ACTIONS = ["run", "grab", "push", "pull", "tackle", "throw", "bow",
           "shine", "score", "goal", "kneel", "hit", "bring", "sleep", "walk",
           "twerk", "celebrate", "eat", "use"]


PLAYERS = ["Alice", "Adam", "Aron", "Bob", "Berkley", "Bush", "Charlie",
           "Karen", "Kevin", "Morris", "Medley", "Oggy", "Lilly", "Yaris"]


def gen_event() -> Generator[tuple[str, str], None, None]:
    while True:
        yield (random.choice(PLAYERS), random.choice(ACTIONS))


def consume_event(
    events: list[tuple[str, str]]
) -> Generator[tuple[str, str], None, None]:
    while len(events) > 0:
        index = random.randrange(len(events))
        yield events.pop(index)


def main() -> None:
    print("=== Game Data Stream Processor ===\n")
    stream = gen_event()
    for i in range(1000):
        name, action = next(stream)
        print(f"Event {i}: Player {name} performed an action of {action}")

    events = [next(stream) for _ in range(10)]
    print(f"Built a list of 10 events: {events}")

    for event in consume_event(events):
        print(f"Got event from list: {event}")
        print(f"Remaining events in the list: {events}")


if __name__ == "__main__":
    main()
