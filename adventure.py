"""A short, single-file choose-your-own-adventure command-line game."""

import sys


def choose(prompt, choices):
    """Prompt until the player enters a valid choice."""
    while True:
        print()
        print(prompt)
        for key, text in choices:
            print(f"{key}. {text}")

        answer = input("> ").strip().lower()
        if any(answer == key.lower() for key, _ in choices):
            return answer
        print("Invalid choice. Please select one of the displayed options.")


def main():
    print("=== The Hidden Valley ===")
    print("You awaken beside a quiet forest path with a backpack at your feet.")

    choice = choose(
        "A trail splits before you.",
        [("1", "Follow the sunlight"), ("2", "Enter the dark forest")],
    )

    if choice == "1":
        choice = choose(
            "A bridge is guarded by a stone statue.",
            [("1", "Cross the bridge"), ("2", "Search the riverbank")],
        )

        if choice == "1":
            choice = choose(
                "A dragon waits beyond the bridge.",
                [("1", "Offer it the golden compass"), ("2", "Challenge it")],
            )

            if choice == "1":
                print("\nThe dragon accepts your gift and opens the valley gate.")
                print("ENDING: Keeper of the Valley")
            else:
                print("\nYou defeat the dragon, but the bridge crumbles behind you.")
                print("ENDING: A Lonely Hero")

        else:
            choice = choose(
                "By the river, you find a hidden canoe.",
                [("1", "Paddle downstream"), ("2", "Return to the trail")],
            )

            if choice == "1":
                print("\nThe canoe carries you safely to a distant village.")
                print("ENDING: The River's Road")
            else:
                print("\nYou return to the trail and discover a safer mountain route.")
                print("ENDING: The Patient Explorer")

    else:
        choice = choose(
            "Deep in the forest, you hear voices behind a silver curtain.",
            [("1", "Step behind the curtain"), ("2", "Hide behind a tree")],
        )

        if choice == "1":
            choice = choose(
                "A mysterious traveler offers you a crystal.",
                [("1", "Take the crystal"), ("2", "Refuse it")],
            )

            if choice == "1":
                print("\nThe crystal illuminates a secret exit back to the valley.")
                print("ENDING: Seeker of Secrets")
            else:
                print("\nYou leave the forest and complete your journey alone.")
                print("ENDING: The Wise Wanderer")

        else:
            print("\nYou remain hidden until a rescue party arrives.")
            print("ENDING: Safely Found")

    print("\nThanks for playing!")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nGame cancelled.")
        sys.exit(0)
