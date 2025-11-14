import tkinter as tk
from tkinter import ttk
import random

from classes import load_characters, pick_ai_character, Computer
from gameplay import print_how_to_play

class GameGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("DR STONE - Fighting Game (GUI)")
        self.root.geometry("980x680")
        self.root.resizable(False, False)

        # backend roster
        self.roster = load_characters()
        self.char_names = [c.name for c in self.roster]


        # game state
        self.player1 = None
        self.player2 = None
        self.ai_enabled = False
        self.current_turn = None # "p1" or "p2"
        
                # build UI
        self.create_character_selection()
        self.create_top_section()
        self.create_log_area()
        self.create_controls_area()

            # -------------------------
    # Character selection area
    # -------------------------
    def create_character_selection(self):
        frame = tk.Frame(self.root, pady=8)
        frame.pack(fill="x")

        tk.Label(frame, text="Player 1 (you):", font=("Arial", 11)).grid(row=0, column=0, padx=6, sticky="e")
        self.p1_choice = ttk.Combobox(frame, values=self.char_names, state="readonly", width=22)
        self.p1_choice.grid(row=0, column=1, padx=6)
        self.p1_choice.current(0)

        tk.Label(frame, text="Player 2:", font=("Arial", 11)).grid(row=0, column=2, padx=6, sticky="e")
        self.p2_choice = ttk.Combobox(frame, values=self.char_names, state="readonly", width=22)
        self.p2_choice.grid(row=0, column=3, padx=6)
        # default to second character
        self.p2_choice.current(1)

            # -------------------------
    # Top section: names, HP bars, buttons
    # -------------------------
    def create_top_section(self):
        frame = tk.Frame(self.root, pady=6)
        frame.pack(fill="x")

        # Player 1 column
        left = tk.Frame(frame)
        left.pack(side="left", padx=40)

        self.p1_name_label = tk.Label(left, text="Player 1", font=("Arial", 14, "bold"))
        self.p1_name_label.pack()

        # health bar + percentage (C + B)
        self.p1_hp_var = tk.DoubleVar(value=100.0)
        self.p1_hp_bar = ttk.Progressbar(left, orient="horizontal", length=200, maximum=100, variable=self.p1_hp_var)


        self.p1_hp_bar.pack(pady=4)
        self.p1_hp_label = tk.Label(left, text="HP: 100%", font=("Arial", 10))
        self.p1_hp_label.pack()

        self.p1_attack_btn = tk.Button(left, text="Attack", width=16, state="disabled",
                                       command=lambda: self.player_action("p1", "attack"))
        self.p1_attack_btn.pack(pady=6)
        self.p1_special_btn = tk.Button(left, text="Special", width=16, state="disabled",
                                        command=lambda: self.player_action("p1", "special"))
        self.p1_special_btn.pack(pady=2)

        # Turn indicator
        center_meta = tk.Frame(frame)
        center_meta.pack(side="left", padx=30)
        self.turn_label = tk.Label(center_meta, text="Turn: -", font=("Arial", 12, "bold"))
        self.turn_label.pack(pady=8)

        # Player 2 column
        right = tk.Frame(frame)
        right.pack(side="right", padx=40)

        self.p2_name_label = tk.Label(right, text="Player 2", font=("Arial", 14, "bold"))
        self.p2_name_label.pack()

        self.p2_hp_var = tk.DoubleVar(value=100.0)
        self.p2_hp_bar = ttk.Progressbar(right, orient="horizontal", length=200, maximum=100, variable=self.p2_hp_var)
        self.p2_hp_bar.pack(pady=4)
        self.p2_hp_label = tk.Label(right, text="HP: 100%", font=("Arial", 10))
        self.p2_hp_label.pack()

        self.p2_attack_btn = tk.Button(right, text="Attack", width=16, state="disabled",
                                       command=lambda: self.player_action("p2", "attack"))
        self.p2_attack_btn.pack(pady=6)
        self.p2_special_btn = tk.Button(right, text="Special", width=16, state="disabled",
                                        command=lambda: self.player_action("p2", "special"))
        self.p2_special_btn.pack(pady=2)

    # -------------------------
    # Center log area
    # -------------------------
    def create_log_area(self):
        frame = tk.Frame(self.root, pady=8)
        frame.pack(fill="both", expand=True, padx=12)

        tk.Label(frame, text="Game Log", font=("Arial", 12)).pack(anchor="w")
        self.log_box = tk.Text(frame, width=110, height=20, state="disabled", wrap="word")
        self.log_box.pack(fill="both", expand=True)

    # -------------------------
    # Bottom controls: mode, difficulty, start
    # -------------------------
    def create_controls_area(self):
        frame = tk.Frame(self.root, pady=8)
        frame.pack(fill="x")

        tk.Label(frame, text="Opponent:", font=("Arial", 11)).grid(row=0, column=0, padx=6, sticky="e")
        self.opponent_type = tk.StringVar(value="human")
        ttk.Combobox(frame, textvariable=self.opponent_type, values=["human", "computer"], state="readonly", width=12).grid(row=0, column=1, padx=6)

        tk.Label(frame, text="Difficulty:", font=("Arial", 11)).grid(row=0, column=2, padx=6, sticky="e")
        self.difficulty = tk.StringVar(value="easy")
        ttk.Combobox(frame, textvariable=self.difficulty, values=["easy", "hard"], state="readonly", width=12).grid(row=0, column=3, padx=6)

        self.start_btn = tk.Button(frame, text="Start Game", width=18, command=self.start_game)
        self.start_btn.grid(row=0, column=4, padx=12)

        # How to play quick button
        self.how_btn = tk.Button(frame, text="How to play (console)", command=print_how_to_play)
        self.how_btn.grid(row=0, column=5, padx=8)

    # -------------------------
    # Logging helper
    # -------------------------
    def log(self, msg):
        self.log_box.config(state="normal")
        self.log_box.insert("end", msg + "\n")
        self.log_box.see("end")
        self.log_box.config(state="disabled")

    # -------------------------
    # Start / setup match
    # -------------------------
    def start_game(self):
        # Validate selection
        p1_name = self.p1_choice.get()
        p2_name = self.p2_choice.get()
        if self.opponent_type.get() == "human" and p1_name == p2_name:
            self.log("ERROR: Player 2 must choose a different character than Player 1.")
            return

        # Load fresh instances (ensure independent objects)
        roster = load_characters()
        self.player1 = next((c for c in roster if c.name == p1_name), None)
        if not self.player1:
            self.log("ERROR: failed to load Player 1.")
            return
        self.player1.reset()

        if self.opponent_type.get() == "human":
            self.player2 = next((c for c in roster if c.name == p2_name), None)
            if not self.player2:
                self.log("ERROR: failed to load Player 2.")
                return
            self.ai_enabled = False
            self.player2.reset()
        else:
            # pick AI excluding P1 name
            diff = self.difficulty.get()
            self.player2 = pick_ai_character(diff, disallow_names=[self.player1.name])
            self.ai_enabled = True
            # ensure computer instance reset is safe
            self.player2.reset()

     # Update UI names and health displays
        self.p1_name_label.config(text=self.player1.name)
        self.p2_name_label.config(text=self.player2.name)
        self.reset_health_displays()


    # choose random starter
        starter = random.choice(["p1", "p2"])
        self.current_turn = starter
        self.log("=== New Match Started ===")
        self.log(f"{self.player1.name} vs {self.player2.name}")
        self.log(f"Starter chosen at random: { 'Player 1' if starter=='p1' else 'Player 2' }")

        # enable/disable buttons according to starter & AI
        self.enforce_turn_buttons()

    # -------------------------
    # UI helpers for health
    # ------------------------- 

        self.p1_hp_var.set(100.0)
        self.p2_hp_var.set(100.0)
        self.p1_hp_label.config(text="HP: 100%")
        self.p2_hp_label.config(text="HP: 100%")
        # ensure progressbar shows full        
        self.p1_hp_bar.update()
        self.p2_hp_bar.update()

        def update_health_displays(self):
        # compute percentages (rounded to 1 decimal)
            if self.player1:
                pct1 = max(0.0, round((self.player1.health / self.player1.max_health) * 100, 1))
                self.p1_hp_var.set(pct1)
                self.p1_hp_label.config(text=f"HP: {pct1}%")
            if self.player2:
                pct2 = max(0.0, round((self.player2.health / self.player2.max_health) * 100, 1))
                self.p2_hp_var.set(pct2)
                self.p2_hp_label.config(text=f"HP: {pct2}%")

        
    # -------------------------
    # Turn enforcement
    # -------------------------
    def enforce_turn_buttons(self):
        # update turn label
        self.turn_label.config(text=f"Turn: {'Player 1' if self.current_turn=='p1' else 'Player 2'}")
        if self.current_turn == "p1":
            # enable P1
            self.p1_attack_btn.config(state="normal")
            self.p1_special_btn.config(state="normal")
            # disable P2 unless it's AI (AI buttons stay disabled)
            if self.ai_enabled:
                self.p2_attack_btn.config(state="disabled")
                self.p2_special_btn.config(state="disabled")
            else:
                self.p2_attack_btn.config(state="disabled")
                self.p2_special_btn.config(state="disabled")
        else:
            # current is p2
            if self.ai_enabled:
                # human P1 buttons disabled, P2 buttons stay disabled (AI runs automatically)
                self.p1_attack_btn.config(state="disabled")
                self.p1_special_btn.config(state="disabled")
                self.p2_attack_btn.config(state="disabled")
                self.p2_special_btn.config(state="disabled")
                # schedule AI action shortly
                self.root.after(500, self.ai_take_turn)
            else:
                # human vs human: enable P2, disable P1
                self.p1_attack_btn.config(state="disabled")
                self.p1_special_btn.config(state="disabled")
                self.p2_attack_btn.config(state="normal")
                self.p2_special_btn.config(state="normal")

            # -------------------------
    # Player actions - invoked by buttons
    # -------------------------
    def player_action(self, who, action_type):
        # who: "p1" or "p2", action_type: "attack" or "special"
        if who == "p1" and self.current_turn != "p1":
            return
        if who == "p2" and self.current_turn != "p2":
            return

        attacker = self.player1 if who == "p1" else self.player2
        defender = self.player2 if who == "p1" else self.player1

        if action_type == "attack":
            dmg = attacker.attack(defender)
            self.log(f"{attacker.name} attacked {defender.name} for {dmg} damage. ({defender.health}/{defender.max_health})")
        else:
            dmg = attacker.special_move(defender)
            self.log(f"{attacker.name} used SPECIAL on {defender.name} for {dmg} damage. ({defender.health}/{defender.max_health})")

        # update health UI
        self.update_health_displays()

        # check for end
        if not defender.is_alive():
            self.log(f"{defender.name} has been defeated! {attacker.name} wins!")
            self.disable_all_buttons()
            return

        # switch turn
        self.current_turn = "p2" if who == "p1" else "p1"
        self.enforce_turn_buttons()

            # -------------------------
    # AI turn logic
    # -------------------------
    def ai_take_turn(self):
        # ensure it's p2's turn and player2 is Computer
        if self.current_turn != "p2" or not isinstance(self.player2, Computer):
            return

        # AI chooses action using its choose_action method
        action = self.player2.choose_action(self.player1)
        if action == "attack":
            dmg = self.player2.attack(self.player1)
            self.log(f"{self.player2.name} (BOT) attacked {self.player1.name} for {dmg} damage. ({self.player1.health}/{self.player1.max_health})")
        else:
            dmg = self.player2.special_move(self.player1)
            self.log(f"{self.player2.name} (BOT) used SPECIAL on {self.player1.name} for {dmg} damage. ({self.player1.health}/{self.player1.max_health})")

        # update health UI
        self.update_health_displays()

        # check for end
        if not self.player1.is_alive():
            self.log(f"{self.player1.name} has been defeated! {self.player2.name} wins!")
            self.disable_all_buttons()
            return

        # return turn to player 1
        self.current_turn = "p1"
        self.enforce_turn_buttons()


            # -------------------------
    # Utilities
    # -------------------------
    def disable_all_buttons(self):
        self.p1_attack_btn.config(state="disabled")
        self.p1_special_btn.config(state="disabled")
        self.p2_attack_btn.config(state="disabled")
        self.p2_special_btn.config(state="disabled")

    def write_log(self, msg):
        self.log(msg)

    # alias log for internal usage
    log = write_log

# -------------------------
# Run application
# -------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = GameGUI(root)
    root.mainloop()


    





        
