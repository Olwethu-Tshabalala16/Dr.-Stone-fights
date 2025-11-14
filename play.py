# play.py - entry point

from classes import load_characters, pick_ai_character
from gameplay import battle, print_how_to_play

def choose_character_prompt(available_chars):
    while True:
        print("\nAvailable fighters:")
        for i, c in enumerate(available_chars, start=1):
            print(f"{i}. {c.name} (HP:{c.max_health} ATK:{c.attack_power} SP:{c.special_damage})")
        sel = input("Select fighter number: ").strip()
        if not sel.isdigit():
            print("Enter a valid number.")
            continue
        idx = int(sel) - 1
        if 0 <= idx < len(available_chars):
            chosen = available_chars.pop(idx)
            return chosen
        print("Selection out of range.")

def main():
    print("=== DR STONE FIGHTING GAME ===")
    while True:
        print("\nMenu:")
        print("1) Play vs Player")
        print("2) Play vs Bot")
        print("3) How to Play")
        print("4) Exit")
        choice = input("Choose (1-4): ").strip()

        if choice == "1":
            # PvP
            roster = load_characters()
            print("\nPlayer 1 choose:")
            p1 = choose_character_prompt(roster)
            print(f"Player 1 picked {p1.name}.\n")

            print("Player 2 choose (no duplicates):")
            p2 = choose_character_prompt(roster)
            print(f"Player 2 picked {p2.name}.\n")

            battle(p1, p2)

        elif choice == "2":
            # PvAI
            roster = load_characters()
            print("\nPlayer choose:")
            p1 = choose_character_prompt(roster)
            print(f"You picked {p1.name}.\n")

            # difficulty
            while True:
                d = input("Select difficulty: 1) Easy 2) Hard : ").strip()
                if d == "1":
                    difficulty = "easy"
                    break
                if d == "2":
                    difficulty = "hard"
                    break
                print("Enter 1 or 2.")

            # pick AI excluding player's chosen name
            ai = pick_ai_character(difficulty, disallow_names=[p1.name])
            print(f"AI picked {ai.name} ({difficulty.upper()}).\n")

            battle(p1, ai)

        elif choice == "3":
            print_how_to_play()

        elif choice == "4":
            print("Goodbye.")
            break

        else:
            print("Invalid selection. Choose 1-4.")

if __name__ == "__main__":
    main()
