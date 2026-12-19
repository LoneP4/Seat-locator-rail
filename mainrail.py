# INDIAN RAILWAY SEAT FINDER
# Run this file using: python main.py


# -------------------- SECOND SITTING (2S) --------------------

def second_sitting(seat):
    if not 1 <= seat <= 108:
        return None

    pattern = [
        "W (Window)",
        "M (Middle)",
        "A (Aisle)",
        "A (Aisle)",
        "M (Middle)",
        "W (Window)"
    ]

    return pattern[(seat - 1) % 6]


# -------------------- CHAIR CAR --------------------

def executive_anubhuti(seat):
    if not 1 <= seat <= 56:
        return None

    pattern = [
        "W (Window)",
        "A (Aisle)",
        "A (Aisle)",
        "W (Window)"
    ]

    position = pattern[(seat - 1) % 4]
    direction = "Down Facing" if seat <= 28 else "Up Facing"
    return f"{position} - {direction}"


def executive_chair(seat):
    return executive_anubhuti(seat)


def chair_car(seat):
    if not 1 <= seat <= 78:
        return None

    if seat <= 4:
        pattern = [
            "W (Window)", "A (Aisle)",
            "A (Aisle)", "W (Window)"
        ]
        position = pattern[seat - 1]
        direction = "Down Facing"

    elif seat <= 39:
        pattern = [
            "W (Window)", "M (Middle)",
            "A (Aisle)", "A (Aisle)", "W (Window)"
        ]
        position = pattern[(seat - 5) % 5]
        direction = "Down Facing"

    elif seat <= 74:
        pattern = [
            "W (Window)", "M (Middle)",
            "A (Aisle)", "A (Aisle)", "W (Window)"
        ]
        position = pattern[(seat - 40) % 5]
        direction = "Up Facing"

    else:
        pattern = [
            "W (Window)", "A (Aisle)",
            "A (Aisle)", "W (Window)"
        ]
        position = pattern[seat - 75]
        direction = "Up Facing"

    return f"{position} - {direction}"


# -------------------- GARIB RATH --------------------

def garib_rath(seat):
    if not 1 <= seat <= 78:
        return None

    berth_map = {
        1: "LB (Lower Berth)",
        2: "MB (Middle Berth)",
        3: "UB (Upper Berth)",
        4: "SL (Side Lower)",
        5: "SM (Side Middle)",
        6: "SU (Side Upper)"
    }

    if seat <= 6:
        return berth_map[seat]

    position = (seat - 7) % 9

    pattern = [
        "LB (Lower Berth)",
        "MB (Middle Berth)",
        "UB (Upper Berth)",
        "LB (Lower Berth)",
        "MB (Middle Berth)",
        "UB (Upper Berth)",
        "SL (Side Lower)",
        "SM (Side Middle)",
        "SU (Side Upper)"
    ]

    return pattern[position]


# -------------------- SLEEPER --------------------

def sleeper_seat(seat):
    if not 1 <= seat <= 80:
        return None

    berth_types = {
        1: "LB (Lower Berth)",
        2: "MB (Middle Berth)",
        3: "UB (Upper Berth)",
        4: "LB (Lower Berth)",
        5: "MB (Middle Berth)",
        6: "UB (Upper Berth)",
        7: "SL (Side Lower)",
        0: "SU (Side Upper)"
    }

    return berth_types[seat % 8]


# -------------------- AC COACHES --------------------

def three_a(seat):
    if not 1 <= seat <= 72:
        return None

    pattern = {
        1: "LB (Lower Berth)",
        2: "MB (Middle Berth)",
        3: "UB (Upper Berth)",
        4: "LB (Lower Berth)",
        5: "MB (Middle Berth)",
        6: "UB (Upper Berth)",
        7: "SL (Side Lower)",
        0: "SU (Side Upper)"
    }

    return pattern[seat % 8]


def three_e(seat):
    if not 1 <= seat <= 88:
        return None

    pattern = {
        1: "LB (Lower Berth)",
        2: "MB (Middle Berth)",
        3: "UB (Upper Berth)",
        4: "LB (Lower Berth)",
        5: "MB (Middle Berth)",
        6: "UB (Upper Berth)",
        7: "SL (Side Lower)",
        0: "SU (Side Upper)"
    }

    return pattern[seat % 8]


def two_a(seat):
    if not 1 <= seat <= 54:
        return None

    pattern = {
        1: "LB (Lower Berth)",
        2: "UB (Upper Berth)",
        3: "LB (Lower Berth)",
        4: "UB (Upper Berth)",
        5: "SL (Side Lower)",
        0: "SU (Side Upper)"
    }

    return pattern[seat % 6]


def first_a(seat):
    if not 1 <= seat <= 26:
        return None

    cabins = {
        1: ("A", "LB (Lower Berth)"),
        2: ("A", "UB (Upper Berth)"),
        3: ("A", "LB (Lower Berth)"),
        4: ("A", "UB (Upper Berth)"),
        5: ("B", "LB (Lower Berth)"),
        6: ("B", "UB (Upper Berth)"),
        7: ("C", "LB (Lower Berth)"),
        8: ("C", "UB (Upper Berth)"),
        9: ("C", "LB (Lower Berth)"),
        10: ("C", "UB (Upper Berth)"),
        11: ("D", "LB (Lower Berth)"),
        12: ("D", "UB (Upper Berth)"),
        13: ("E", "LB (Lower Berth)"),
        14: ("E", "UB (Upper Berth)"),
        15: ("F", "LB (Lower Berth)"),
        16: ("F", "UB (Upper Berth)"),
        17: ("F", "LB (Lower Berth)"),
        18: ("F", "UB (Upper Berth)"),
        19: ("G", "LB (Lower Berth)"),
        20: ("G", "UB (Upper Berth)"),
        21: ("G", "LB (Lower Berth)"),
        22: ("G", "UB (Upper Berth)"),
        23: ("H", "LB (Lower Berth)"),
        24: ("H", "UB (Upper Berth)"),
        25: ("H", "LB (Lower Berth)"),
        26: ("H", "UB (Upper Berth)")
    }

    cabin, berth = cabins[seat]
    return f"{berth} | Cabin {cabin}"


# -------------------- CENTRAL COACH DIRECTORY --------------------

coaches = {
    # Second Sitting
    "D": second_sitting,
    "J": second_sitting,

    # Chair Car
    "K": executive_anubhuti,
    "E": executive_chair,
    "C": chair_car,

    # Garib Rath
    "G": garib_rath,

    # Sleeper
    "S": sleeper_seat,

    # AC coaches
    "B": three_a,   # 3A
    "M": three_e,   # 3E
    "A": two_a,     # 2A
    "AE": two_a,    # 2A alias as in the supplied code
    "H": first_a    # 1A
}

capacities = {
    "D": 108, "J": 108,
    "K": 56, "E": 56, "C": 78,
    "G": 78,
    "S": 80,
    "B": 72, "M": 88, "A": 54, "AE": 54, "H": 26
}


# -------------------- MAIN PROGRAM --------------------

def main():
    print("INDIAN RAILWAY SEAT FINDER")
    print("\nCoach codes:")
    print("2 Seating: D, J | Chair: K, E, C")
    print("Garib Rath: G | Sleeper: S")
    print("AC: B (3A), M (3E), A/AE (2A), H (1A)")

    while True:
        coach_input = input("\nEnter coach: ").upper().strip()

        # Remove digits so that S4 becomes S, B2 becomes B, etc.
        coach_type = "".join(character for character in coach_input if character.isalpha())

        if coach_type not in coaches:
            print("Invalid or unsupported coach. Please check the coach code.")
            continue

        try:
            seat = int(input("Enter seat number: ").strip())
        except ValueError:
            print("Invalid input! Enter a numeric seat number.")
            continue

        result = coaches[coach_type](seat)

        if result is not None:
            print("\n---------- RESULT ----------")
            print(f"Coach: {coach_input}")
            print(f"Seat number: {seat}")
            print(f"Seat position: {result}")
            print("----------------------------")
        else:
            print(f"Invalid seat number! Valid range: 1-{capacities[coach_type]}.")

        while True:
            again = input("\nSearch another seat? (Y/N): ").upper().strip()
            if again in ("Y", "N"):
                break
            print("Please enter Y or N.")

        if again == "N":
            print("\nThank you for using Indian Railway Seat Finder!")
            break


if __name__ == "__main__":
    main()
