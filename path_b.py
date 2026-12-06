"""Path B --> Callout to escape with cellmate (George)"""
from inventory import add_item
from SaveSystem import save_game


def path_b(state):
    state.scene = "path_b"
    save_game(state)

    #Beginning; calling out to George (first item exchange)
    print("\nBold choice...with the cell door open, you call out in hopes that another cellmate may answer.\n\nA voice murmuring behind you, a short figure introduces himself as George.\nGeorge reaches into his pocket to grab something.\n\nA flashlight! Perfect. He hands it to you.\n")
    add_item(state.inventory,"Flashlight")
    print("\nGeorge offers to take a vent by the top bunk to your left or squeeze through the manhole beneath you.")
    print()


    # Choice 1 (vents or sewers)
    path_b_choice=input("Will you crawl through the vents or scavenger through the sewers? (vents or sewers): ").strip().lower()
    print()
    while path_b_choice not in ("vents", "sewers"):
        path_b_choice=input("Invalid option, please select vents or sewers: ").strip().lower()
    if path_b_choice == "vents":
        vents(state)
    elif path_b_choice == "sewers":
        sewers(state)


def vents(state):
    state.scene = "path_b_vents"
    save_game(state)

    print("You barely fit into the vents...\n")
    print("It's near pitch black in here, you decide to use the flashlight George gave you.")
    print("As you crawl forwards, you notice a sticky note attached to a gate.\nThis blocks you from continuing through the vents.\n'I've seen these in movies, it must be a puzzle!' George exclaims.")
    print("The combination lock on the gate requires 6 digits.\n")
    print("You unfold the note and it reads\n\n...'This gate is powerful, if you have some sort of IQ, I'll let you pass.'\n\n1)Days in a week times two.\n\n2)How many hours are in a day?\n")
    print("How many minutes are in an hour?\n\n")

    code = input("Enter the 6-digit combination: ").strip()
    while len(code) != 6 or not code.isdigit():
        code = input("The gate does not move. Please try again with 6-digit combination: ").strip()
    
    tries = 1

    #Only 6-digit combinations count as an attempt, and loop runs until 'while' condition is false (if code is not 142460 and less than 3 attempts)
    while code != "142460" and tries < 3:
        code = input("The gate does not budge! Please try again: ").strip() 
        tries += 1

    if code == "142460":
        print("\nDing! Ding! The gate whirs open.\n\n")

    else:
        print("The lock jams and your combination no longer takes your inputs.\n\n")
        print("'YOU IDIOT, LOOK WHAT YOU'VE DONE!!', George yells.\n\nA creature comes crawling towards you both...\n")
        print("GAME OVER. Whomp Whomp...\n")


def sewers(state):
    state.scene = "path_b_sewers"
    save_game(state)

    print("You manage to slip through the manhole and a funky smell fills your nostrils.\n\nYuck, you're really in a sewer tunnel right now.\n\nYou flip your flashlight on.")
    

    #add main ones to story.py later and call it in main.py
    #will adjust the text spacing later (time consuming)