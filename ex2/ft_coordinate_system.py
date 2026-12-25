import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        line = input("Enter the player coordinates in 'x,y,z' format: ")
        parts = line.split(',')
        if (len(parts) != 3):
            print("invalid format")
            continue
        values: list[float] = []
        for part in parts:
            text = part.strip()
            try:
                values.append(float(text))
            except ValueError as error:
                print(f"Error found about {text}: {error}")
                break
        if len(values) == 3:
            return (values[0], values[1], values[2])


def get_distance(a: tuple[float, float, float],
                 b: tuple[float, float, float]) -> float:
    distance = math.sqrt(((b[0] - a[0]) ** 2) +
                         ((b[1] - a[1]) ** 2) +
                         ((b[2] - a[2]) ** 2))
    return distance


if __name__ == "__main__":
    print("=== Player Coordinate System ===\n")
    print("Get Coordinates of First Player...")
    p1 = get_player_pos()
    print(f"1st player's position: x= {p1[0]}, y= {p1[1]}, z= {p1[2]}")
    center = (0.0, 0.0, 0.0)
    distance = get_distance(p1, center)
    print(f"Distance from the center: {distance}\n")
    print("Get Coordinates of Second Player...")
    p2 = get_player_pos()
    print(f"2nd Player's position: x= {p2[0]}, y= {p2[1]}, z= {p2[2]}")
    player_dis = get_distance(p1, p2)
    print(f"Distance between your players: {player_dis:.4f}")
