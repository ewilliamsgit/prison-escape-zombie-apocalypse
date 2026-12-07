"""Path B --> Callout to escape with cellmate (George)"""
from inventory import add_item, remove_item, show_inventory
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
    path_b_choice=input("Will you crawl through the vents or scavenge through the sewers? (vents or sewers): ").strip().lower()
    print()
    while path_b_choice not in ("vents", "sewers"):
        path_b_choice=input("Invalid option, please select vents or sewers: ").strip().lower()
    if path_b_choice == "vents":
        vents(state)
    elif path_b_choice == "sewers":
        sewers(state)

def rooftop(state): 
    state.scene = "path_b_rooftop"
    save_game(state)
    print("You burst the rooftop door open, in hopes to spot a helicopter...\n\n")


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
        print("You continue to crawl the vents... About 5 minutes in the flashlight dies.\n\n")
        print("'WHY WOULD YOU GIVE ME A NEARLY DEAD FLASHLIGHT!!?', you say in a frustrating manner.\n\n")
        remove_item(state.inventory, "Flashlight")
        show_inventory(state.inventory)

        print("\nWhile navigating through the dark vents, you drop down at the nearest vent and George follows.\n\n")
        print("You land in a dimly lit area with a flickering emergency light above.\n\n")
        print("You estimate about a minute before the next wave of zombies come rushing.\n\n")
        print("To your left, you see an emergency exit...The coast is currently clear... at least right now.\n\n")
        print("On the right, stairs lead to the rooftop, where you hear a helicopter overhead!\n\n")

        direction = input("Do you sprint towards emergency exit on the 'left', or go 'right' towards the roof? (left or right): ").strip().lower()
        while direction not in ("left", "right"):
            direction = input("Invalid choice, please choose left or right: ").strip().lower()
        if direction == "left":
            emergency_exit(state)
        elif direction == "right":
            rooftop(state)
    else:
        print("The lock jams and your combination no longer takes your inputs.\n\n")
        print("'YOU IDIOT, LOOK WHAT YOU'VE DONE!!', George yells.\n\nA creature comes crawling towards you both...\n")
        print("GAME OVER. Whomp Whomp...\n")
        
#Rooftop introduction
def rooftop(state):
    state.scene = "path_b_rooftop"
    save_game(state)

    print("\nYou climb up the staircase with George following you.\n\n")
    print("You bust the door open towards the rooftop.\n\n")
    print("'This is Officer Jimmy! I'm going to drop this rope and you both grab onto it ok!?', he yells.\n\n")
    print("LOOK BEHIND YOU! Zombies come rushing out the door.\n\n")
    print("You must act fast, NOW! Time is running out...\n\n")
    print("There is only enough time for one of you to leap and make it on the rope...\n\n")
    

#Sacrifice option
    sacrifice=input("Who will you sacrifice? (me or George): ").strip().lower()
    while sacrifice not in ("me","george"):
        sacrifice = input("Not a valid name, please type me or george: ").strip().lower()


#Sacrifice result
    if sacrifice == "me":
        print("\nYou tell yourself that George deserves to make it out alive more than you...\n\n")
        print("GEORGE GO!! You run towards the opposite direction to buy George time...\n\n")
        print("As the horde pins your arm and eats you alive, you notice George trying to pry them off..\n\n")
        print("The horde ends up taking George too. What a guy...\n\n")
        print("GAME OVER\n")


    elif sacrifice == "george":
        print("\nOW! ARE YOU PSYCHO!!?, George yelps as you push him towards the horde.\n\n")
        print("You're sprinting towards the helicopter...can you really make that jump?\n\n")
        print("You leap...YOU BARELY HANG ON BY A THREAD!\n\n")
        print("As you secure your spot in the helicopter, you see George being eaten up.\n\n")
        print("Your gut wrenches at the sight as you're flown to safety.\n")
        print("ENDING REACHED\n")





def emergency_exit(state):
    state.scene = "path_b_emergency_exit"
    save_game(state)


#Running to the parked bus
    print("\nYou rush to the left and truck through the emergency exit doors!! Adrenaline really is a killer...\n\n")
    print("LOOK! ABOUT 20 YARDS YONDER, I SEE A BUS!!, George jumps with joy...\n\n")
    print("As you and George gather your breaths, you realize the bus is locked...\n\n")
    print("'THERE AREN'T ANY KEYS MAN!! WHAT DO WE DO!??, you ask as you pace around frantically...\n\n")
    print("'Looks like we're going to hotwire this bad boy', George says and smirks.\n\n")


#Puzzle to unlock bus
    print("You pry the bus hood open and see a stickynote and 3 wires...\n\n")
    print("'This was the best thing I could find...Only someone who can solve this deserves leaving this place..\n\n")
    print("The sticky note reads [use no spaces]...\n\n")
    print("First, the color of a stop sign.\n")
    print("Next, the color of vanilla ice cream.\n")
    print("Lastly, what color is the sea?\n")

    wires = input("Type the order of wires with no spaces (ex. bluepurplegray): ").strip().lower()
    tries = 1

    while wires != "redwhiteblue" and tries < 3:
        wires = input("You manage to make spark, but the bus wont start. Try again.\n ").strip().lower()
        tries += 1 

    if wires == "redwhiteblue":
        print("\nBRRR....The engine starts and the doors unlock. 'LOOK, HOP IN' George tells you...\n\n")
        print("\nIt's extremely chilly today...Why is the bus moving so slow?\n")
        print("PUSH THE GAS MAN!! LET ME DRIVE..', George screams at you.\n\n")
        print("As he bumps you off, you notice a couple zombies are gripping the steps.\n")
        print("You spot a crowbar at the front seat and leap to pick it up")

#Crowbar added to inventory & used
        add_item(state.inventory, "Crowbar")
        print("\nYou viciously swing the crowbar knock the zombies off the steps..\n")
        print("On your last swing, the crowbar gets stuck and you decide to abandon it.\n")
        remove_item(state.inventory, "Crowbar")
        show_inventory(state.inventory)
        print("\nGeorge pushes hard on the gas and you jerk backwards...")
        print("'WE'RE HERE!!! This is the closest survivor camp I could find', says George\n\n")
        print("Your new home...For who knows how long. Better than being dead right??\n\n")
        print("THE END?...")

#3 failed attempts = death
    else:
        print("\nThe wires fuzz and shocks your hand..\n")
        print("The loud noise from your shriek causes a horde of zombies to rush out the emergency door.\n")
        print("As you and George sprint towards the forest, the horde corners you...\n")
        print("You were so close...GAME OVER\n")    


    
        

def sewers(state):
    state.scene = "path_b_sewers"
    save_game(state)

    print("You manage to slip through the manhole and a funky smell fills your nostrils.\n\nYuck, you're really in a sewer tunnel right now.\n\nYou flip your flashlight on.")
    print("More coming soon....")
    

    #add main ones to story.py later and call it in main.py
    #will adjust the text spacing later (time consuming)

