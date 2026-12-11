# id remove the comments but keeping it for now you can remove it if you think my comments are good enough. I hope I lifted some work for you.-Alejandro
# if you have any issues regarding my comments please notify me on discord @senseless driver -Alejandro

# imports
import json
import os
import signal
import sys
import hashlib
import datetime
from dataclasses import dataclass, field, asdict

# File where game progress will be stored
SAVE_FILE = "savegame.json" 
LOG_FILE = "audit_log.txt"    #specific file (part of 'Cyber-Pack' where security events are logged)

# Ver number of save file
SAVE_VERSION = 1 

# autosave after this many commands that changed the game
AUTOSAVE_EVERY = 5  


# ------------------------------ GAME STATE ------------------------------ 
# Data class automatically generates methods such as __init__
# Used to store player current game data
@dataclass
class GameState:
    __dataclass_fields__ = None # I think python automatically creates "__dataclass _fields__ when using @dataclass but im unsure we would have to test this -Alejandro
    
    #Default player name
    name: str = "Adventurer"
    
    # Player current location in game
    location: str = "village" 
    
    # Current game scene
    scene: str = "start"

    #List all items collected by player containing 
    #default_factory=list makes a separate emtpy list for each player
    inventory: list = field(default_factory=list)

    # Tracks whether Guard NPC from part C is alive
    guard_alive: bool = True


# ------------------------------ CYBER PACK --------------------------------
def log_event(event, details=""):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a") as f: 
        f.write(timestamp + " - " + event + " - " + details + "\n")

def make_hash(state_dict):
    text = json.dumps(state_dict, sort_keys = True)
    return hashlib.sha256(text.encode()).hexdigest()

# ------------------------------ SAVE / LOAD ------------------------------

def save_game(state: GameState, path: str = SAVE_FILE) -> None:
    """
    Saves current game state to a JSON file (should be at line 9 "savegame.json"

    The save is written to be temporary initially 
    os.replace() replaces old save file with the new one.
    This helps prevent corrupted saves if the program crashes while writing the file.
    """
    """Write the save file atomically so a crash can't corrupt it."""
    
    # Convert the GameState into a dictionary and include save file ver number
    state_dict= asdict(state)
    data = {"version": SAVE_VERSION, "state": state_dict, "hash": make_hash(state_dict)}

    # Create the name of temp file
    tmp_path = path + ".tmp"

    #Open the temp file in write mode then converts the dirionary into formatted JSON and write it to the file
    with open(tmp_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    # replace the old save file with the temp file. This is an atomic operation on the same filesystem
    os.replace(tmp_path, path)  # atomic swap
    log_event("SAVE_ATTEMPT" , "SUCCESS -Scene=" + state.scene)

def load_game(path: str = SAVE_FILE):
    """
    Loads the saved game from JSON file

    Returns:
        GameState: The loaded game state if the save is valid
        None: If the save file does not exist or can't be loaded
    """
    """Return a GameState from disk, or None if there is no usable save."""

    # Check if a save file exsists
    if not os.path.exists(path):
        return None
    try:
        # Opens save file in read mode
        with open(path, "r", encoding="utf-8") as f:

            # Read the Json data and convert it into a Python
            data = json.load(f)

        if make_hash(data["state"]) != data.get("hash"):
            print("Save file has been tampered with! Loading new game..")
            log_event("LOAD_ATTEMPT", "FAIL - save tampered with")
            return None

        
        # Get the names of all fields defined in the GameState dataclass
        # Allows program to ignore unknown fields in save file (correct me if im wrong)
        # Only keep keys GameState knows about, so old/new saves don't crash. # You should replace my comment in line 92 with this
        valid = GameState.__dataclass_fields__.keys()

        # Keep only saved values that match existing GameState fields. Helps with compatiblity 
        fields = {k: v for k, v in data["state"].items() if k in valid}
        log_event("LOAD_ATTEMPT", "SUCCESS")
        return GameState(**fields)
    except (json.JSONDecodeError, KeyError, TypeError, OSError):
        print("Save file looks damaged. Starting a new game.")
        return None


# ------------------------------ GAMEPLAY ------------------------------
# Dictonary containting the available locations and their descriptions. Each location name is with a description shown to the player. 
LOCATIONS = {
    "village": "A quiet village. Paths lead to the forest and the cave.",
    "forest": "A dense forest. You hear birds. A path leads back to the village.",
    "cave": "A damp cave. Something glitters in the dark. Exit leads to the village.",
}

# INstructions shown when the player enters the "HELP" command
HELP_TEXT = """Commands:
  look            - describe your surroundings
  go <place>      - travel (village, forest, cave)
  search          - look around for items
  stats           - show your character
  help            - show this message
  quit            - save and exit"""


def handle_command(state: GameState, line: str) -> bool:
    """
    Processes a command entered by the player.

    Args:
        state: The current game state.
        line: The command entered by the player.

    Returns:
        True: Continue playing.
        False: Exit the game.
    """
    """Process one command. Returns False when the player wants to quit."""

    # Remove unncesssary spaces, converts the command to lowercase, and split it into separate words. 
    parts = line.strip().lower().split()

    # Ignores emtpy commands
    if not parts:
        return True

    # The first word is the command and any remaining words are treating as arguments (correct me if im wrong -Alejandro)
    cmd, args = parts[0], parts[1:]

    # Handles the quit and exit commands 
    if cmd in ("quit", "exit"):
        return False

    # Display the available commands
    elif cmd == "help":
        print(HELP_TEXT)

    # Display the description of player's current location
    elif cmd == "look":
        print(LOCATIONS[state.location])

    # Handles movement between locations
    elif cmd == "go":

        # Checks whether the player provided a destination to move to
        if not args:
            print("Go where?")

        # Check whether the desired destination exists
        elif args[0] not in LOCATIONS:
            print(f"You don't know a place called '{args[0]}'.")

        # Prevents player from travelling to their current location
        elif args[0] == state.location:
            print("You're already here.")
        else:
            # Update player's current location
            state.location = args[0]

            # Informs player that they have moved
            print(f"You travel to the {state.location}.")

            # Displays the descriuption of the new locaiton
            print(LOCATIONS[state.location])

    # Handles the search command
    elif cmd == "search":

        # If the player is in the cave and has not collected the "ruby"
        if state.location == "cave" and "ruby" not in state.inventory:

            # Adds the "ruby" to player's inventory
            state.inventory.append("ruby")

            # Informs the player that they have found an item
            print("You found a ruby!")
        else:

            #Displays this message if there are no items to collect
            print("You find nothing of interest.")

    #Display the player's current statisitcs
    elif cmd == "stats":
        print(f"Name: {state.name}")
        print(f"Location: {state.location}")

        # Displays all inventory items separated by commas. If the inventory is empty, it will display the word "empty"
        print(f"Inventory: {', '.join(state.inventory) or 'empty'}")

    # Handles unrecognised commands
    else:
        print("Unknown command. Type 'help' for a list.")

    #Return True to keep game running
    return True

# ------------------------------ MAIN GAME LOOP ------------------------------
def main() -> None:
    """
    Main function that controls the game.

    Loads an existing save or starts a new game, processes commands from player, performs automatic saves,
    and saves the game when the player quits. 
    """

    # Attempt to load an existing saved game
    state = load_game()

    # If a valid save exists, welcomethe returning player by string print
    if state:
        print(f"Welcome back, {state.name}!")
    else:

        # Asks the player for their name, defaulted name "Adventurer" when no name is entered
        name = input("Enter your name: ").strip() or "Adventurer"

        # Create a new GameState object with the chosen name
        state = GameState(name=name)

        # Welcomes new player
        print(f"Welcome, {state.name}!")

    # Shows description of palyer's starting location
    print(LOCATIONS[state.location])

    # explains the avaible commands and autosave function
    print(f"Type 'help' for commands. The game auto-saves every "
          f"{AUTOSAVE_EVERY} actions and when you quit.\n")

    # Turn a termination signal into a normal exit so the final save runs.
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(0))

    
    previous_state = asdict(state)  # snapshot used to detect changes between commands # id move this comment above the code for formatting -Alejandro

    # Tracks number of game changing commands since last save
    changes_since_save = 0

    try:
        #main loopL: continues until player has quit
        while True:

            #Asks the player to enter a command
            line = input("> ")

            #Processes the command, If returns false, exit loop
            if not handle_command(state, line):
                break

            # Convert current game state into a dictionary
            # Compare it with the previous snapshot to detect changes 
            # Count only commands that actually changed the game state.
            if asdict(state) != previous_state:

                #counter increases if the game state has changed 
                changes_since_save += 1

                # Update the snapshot to the latest game state
                previous_state = asdict(state)

            # check whether the autosave threshold has been reached
            if changes_since_save >= AUTOSAVE_EVERY:

                # Save the current game state
                save_game(state)

                # Reset the counter after a save
                changes_since_save = 0

                # Informs the player that an automatic save has occurred
                print("(autosaved)")

    # Handle Ctrl+C and Ctrl+D without displaying a trace back (correct me if im wrong -Alejandro)
    except (KeyboardInterrupt, EOFError):
        print()  # tidy newline after Ctrl+C / Ctrl+D # Again id move this above your code for proper python doc format -Alejandro
    finally:
        # Final save on the way out, covering anything since the last autosave.
            save_game(state)
        
            # Informs player that the game has been saved
            print("Game saved. Goodbye!")

# Cehcks if this file is being execuded directly, rather tha being importated as a module into another file
if __name__ == "__main__":

    # calling main function
    main()
