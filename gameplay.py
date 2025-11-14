# gameplay.py - core gameplay, rules, and battle loop

import random
from classes import Player, Computer, load_characters

# Strict rules
GAME_RULES = [
    "No cheating. Any attempt to manipulate inputs or code results in an immediate loss.",
    "Turns are mandatory. You must choose an action when prompted.",
    "Actions are final. Once selected, an action cannot be undone.",
    "Character stats may not be altered manually.",
    "No restarting a battle once it begins.",
    "The only victory condition is reducing the opponent's health to zero.",
    "Follow all on-screen prompts exactly as instructed.",
    "System decisions are final and cannot be disputed."
]

def print_rules():
    print("=== GAME RULES ===")
    shuffled = GAME_RULES.copy()
    random.shuffle(shuffled)
    for r in shuffled:
        print(f"- {r}")
    print("===================\n")

def print_how_to_play():
    print("=== HOW TO PLAY ===")
    print("1. Choose your fighter from the character list.")
    print("2. Select a mode: Play vs Player OR Play vs Bot.")
    print("3. If vs Bot, choose difficulty: Easy or Hard.")
    print("4. When a match starts a random starter is chosen.")
    print("5. On your turn, choose: 1) Attack 2) Special Move")
    print("6. HP is shown after every attack. Match ends when one fighter reaches 0 HP.")
    print("7. No duplicate characters allowed in PvP. Actions are final.")
    print("====================\n")

def _show_health(a, b):
    print(f"{a.name} HP: {a.health}/{a.max_health} | {b.name} HP: {b.health}/{b.max_health}")

def player_choose_action(player):
    # returns "attack" or "special"
    while True:
        print(f"\n{player.name}'s turn:")
        print("1) Attack")
        print("2) Special Move")
        choice = input("Choose action (1/2): ").strip()
        if choice == "1":
            return "attack"
        if choice == "2":
            return "special"
        print("Invalid choice. Enter 1 or 2.")

def _execute_action(actor, action, target):
    if action == "attack":
        dmg = actor.attack(target)
        print(f"{actor.name} attacks {target.name} for {dmg} damage.")
    else:
        dmg = actor.special_move(target)
        print(f"{actor.name} uses SPECIAL on {target.name} for {dmg} damage.")
    _show_health(actor, target)

def battle(player1, player2):
    """
    1v1 battle. player1 and player2 are Player or Computer instances.
    Random starter chosen. Fixed rotation thereafter.
    """
    # reset HP/stamina to ensure fresh match
    player1.reset()
    player2.reset()

    print_rules()
    print(f"Match: {player1.name} vs {player2.name}\n")

    starter = random.choice([1, 2])
    if starter == 1:
        current, other = player1, player2
        print(f"{player1.name} will start.")
    else:
        current, other = player2, player1
        print(f"{player2.name} will start.")

    # Main loop
    while player1.is_alive() and player2.is_alive():
        # determine action
        if isinstance(current, Computer):
            action = current.choose_action(other)
        else:
            action = player_choose_action(current)

        # execute
        _execute_action(current, action, other)

        # check end
        if not other.is_alive():
            print(f"\n{other.name} has been defeated! {current.name} wins!")
            return current.name

        # switch turns
        current, other = other, current

    # fallback
    if player1.is_alive():
        return player1.name
    return player2.name
