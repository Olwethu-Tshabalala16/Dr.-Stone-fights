
import random

class Player:
    def __init__(self, name, max_health, attack_power, defense=0, special_damage=None, stamina=100):
        self.name = name
        self.max_health = max_health
        self.health = max_health
        self.attack_power = attack_power
        self.defense = defense
        self.stamina = stamina
        self.max_stamina = stamina
        # special_damage: if None, special will be same as attack_power * 1.5
        self.special_damage = special_damage if special_damage is not None else int(self.attack_power * 1.5)

    def is_alive(self):
        return self.health > 0

    def take_damage(self, amount):
        damage = max(0, amount - self.defense)
        self.health = max(0, self.health - damage)
        return damage

    def attack(self, target):
        damage_done = target.take_damage(self.attack_power)
        return damage_done

    def special_move(self, target):
        # simple special: costs stamina (not strictly enforced here) and deals special_damage
        damage_done = target.take_damage(self.special_damage)
        return damage_done

    def reset(self):
        self.health = self.max_health
        self.stamina = self.max_stamina

    def __repr__(self):
        return f"<{self.name} HP:{self.health}/{self.max_health} ATK:{self.attack_power} SP:{self.special_damage}>"

class Computer(Player):
    def __init__(self, name, max_health, attack_power, defense=0, special_damage=None, stamina=100, difficulty="easy"):
        super().__init__(name, max_health, attack_power, defense, special_damage, stamina)
        self.difficulty = difficulty.lower()
        # Behaviour parameters
        if self.difficulty == "easy":
            self.special_chance = 0.25 # uses special randomly when available
        else: # hard
            self.special_chance = 0.75 # much more likely to use special

    def choose_action(self, opponent):
        """Return 'attack' or 'special' according to difficulty and randomness."""
        if self.difficulty == "easy":
            if random.random() < self.special_chance:
                return "special"
            return "attack"
        else: # hard
            # hard prefers special if it is stronger or with decent chance
            if random.random() < self.special_chance:
                return "special"
            return "attack"

# -------------------------
# Roster and helper funcs
# -------------------------
def load_characters():
    """
    Returns a list of Player instances (base stats).
    Names chosen from Dr. Stone as requested.
    """
    roster = [
        Player("Senku", 100, 12, defense=2, special_damage=20),
        Player("Chrome", 95, 11, defense=1, special_damage=18),
        Player("Gen", 90, 10, defense=1, special_damage=16),
        Player("Yuzuriha", 98, 11, defense=2, special_damage=17),
        Player("Suika", 80, 9, defense=0, special_damage=12),
        Player("Tsukasa", 140, 20, defense=4, special_damage=30),
        Player("Hyoga", 130, 18, defense=3, special_damage=28),
        Player("Kohaku", 115, 16, defense=3, special_damage=24),
        Player("Kinro", 120, 15, defense=3, special_damage=22),
        Player("Magma", 135, 19, defense=3, special_damage=25),
    ]
    return roster

def split_piles(characters):
    """
    Simple rule-based split into weak (easy) and tough (hard) pools.
    This uses base max_health and attack_power to determine grouping.
    """
    weak = []
    tough = []
    for c in characters:
        # heuristic: lower health or low attack -> weak
        if c.max_health <= 105 and c.attack_power <= 15:
            weak.append(c)
        else:
            tough.append(c)
    return weak, tough

def pick_ai_character(difficulty, disallow_names=None):
    """
    Return a new Computer object chosen from the correct pool, optionally
    excluding names listed in disallow_names (to prevent duplicates).
    """
    disallow_names = set(disallow_names or [])
    roster = load_characters()
    weak, tough = split_piles(roster)

    pool = weak if difficulty == "easy" else tough
    # filter out disallowed
    pool = [p for p in pool if p.name not in disallow_names]
    if not pool:
        # fallback: allow any that is not disallowed
        pool = [p for p in roster if p.name not in disallow_names]
        if not pool:
            # as last resort, return a default weak bot
            return Computer("DefaultBot", 90, 10, difficulty=difficulty)

    choice = random.choice(pool)
    # return a Computer instance instantiated with same stats
    return Computer(choice.name, choice.max_health, choice.attack_power, choice.defense, choice.special_damage, choice.max_stamina, difficulty=difficulty)
