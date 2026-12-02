import json
import os
import signal
import sys
from dataclasses import dataclass, field, asdict

SAVE_FILE = "savegame.json"
SAVE_VERSION = 1
AUTOSAVE_EVERY = 5  # autosave after this many commands that changed the game


# game state
@dataclass
class GameState:
    __dataclass_fields__ = None
    name: str = "Adventurer"
    health: int = 100
    gold: int = 0
    location: str = "village"
    inventory: list = field(default_factory=list)


# save / load
def save_game(state: GameState, path: str = SAVE_FILE) -> None:
    """Write the save file atomically so a crash can't corrupt it."""
    data = {"version": SAVE_VERSION, "state": asdict(state)}
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    os.replace(tmp_path, path)  # atomic swap


def load_game(path: str = SAVE_FILE):
    """Return a GameState from disk, or None if there is no usable save."""
    if not os.path.exists(path):
        return None
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        # Only keep keys GameState knows about, so old/new saves don't crash.
        valid = GameState.__dataclass_fields__.keys()
        fields = {k: v for k, v in data["state"].items() if k in valid}
        return GameState(**fields)
    except (json.JSONDecodeError, KeyError, TypeError, OSError):
        print("Save file looks damaged. Starting a new game.")
        return None


# gameplay
LOCATIONS = {
    "village": "A quiet village. Paths lead to the forest and the cave.",
    "forest": "A dense forest. You hear birds. A path leads back to the village.",
    "cave": "A damp cave. Something glitters in the dark. Exit leads to the village.",
}

HELP_TEXT = """Commands:
  look            - describe your surroundings
  go <place>      - travel (village, forest, cave)
  search          - look around for items or gold
  stats           - show your character
  help            - show this message
  quit            - save and exit"""


def handle_command(state: GameState, line: str) -> bool:
    """Process one command. Returns False when the player wants to quit."""
    parts = line.strip().lower().split()
    if not parts:
        return True
    cmd, args = parts[0], parts[1:]

    if cmd in ("quit", "exit"):
        return False
    elif cmd == "help":
        print(HELP_TEXT)
    elif cmd == "look":
        print(LOCATIONS[state.location])
    elif cmd == "go":
        if not args:
            print("Go where?")
        elif args[0] not in LOCATIONS:
            print(f"You don't know a place called '{args[0]}'.")
        elif args[0] == state.location:
            print("You're already here.")
        else:
            state.location = args[0]
            print(f"You travel to the {state.location}.")
            print(LOCATIONS[state.location])
    elif cmd == "search":
        if state.location == "cave" and "ruby" not in state.inventory:
            state.inventory.append("ruby")
            print("You found a ruby!")
        elif state.location == "forest":
            state.gold += 5
            print("You find 5 gold coins under a log.")
        else:
            print("You find nothing of interest.")
    elif cmd == "stats":
        print(f"Name: {state.name}  HP: {state.health}  Gold: {state.gold}")
        print(f"Location: {state.location}")
        print(f"Inventory: {', '.join(state.inventory) or 'empty'}")
    else:
        print("Unknown command. Type 'help' for a list.")
    return True


def main() -> None:
    state = load_game()
    if state:
        print(f"Welcome back, {state.name}!")
    else:
        name = input("Enter your name: ").strip() or "Adventurer"
        state = GameState(name=name)
        print(f"Welcome, {state.name}!")

    print(LOCATIONS[state.location])
    print(f"Type 'help' for commands. The game auto-saves every "
          f"{AUTOSAVE_EVERY} actions and when you quit.\n")

    # Turn a termination signal into a normal exit so the final save runs.
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(0))

    previous_state = asdict(state)  # snapshot used to detect changes between commands
    changes_since_save = 0

    try:
        while True:
            line = input("> ")
            if not handle_command(state, line):
                break

            # Count only commands that actually changed the game state.
            if asdict(state) != previous_state:
                changes_since_save += 1
                previous_state = asdict(state)
            if changes_since_save >= AUTOSAVE_EVERY:
                save_game(state)
                changes_since_save = 0
                print("(autosaved)")
    except (KeyboardInterrupt, EOFError):
        print()  # tidy newline after Ctrl+C / Ctrl+D
    finally:
        # Final save on the way out, covering anything since the last autosave.
        save_game(state)
        print("Game saved. Goodbye!")


if __name__ == "__main__":
    main()
    sys.exit(0)