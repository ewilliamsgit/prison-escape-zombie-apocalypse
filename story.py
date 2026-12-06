#def main():
    #start_story()
    #inventory = []
    #path_choice(inventory)

#if __name__== "__main__":
    #main()

from inventory import add_item, remove_item, show_inventory
from SaveSystem import GameState, save_game, load_game

def start_story():
    print("You've just woken up in an open jail cell...\nThe alarms are blaring and you hear scratching outside your walls...\n")
    print("Just as you're about to open the cell door, you see a guard running from... ZOMBIES!!!\nLooks like you're in a zombie apocalypse!\n")
    print("After some pondering, you decide that there's only three logical situations where you survive:\n")

def path_choice(state):    
    choice=input("A).Look for your own way out!\n\nB).Call out to your cellmate for help!\n\nC).Go to the security room to gather weapons and supplies!\nWhich option do you choose? (Enter A, B, or C): \n").strip().upper()
    while choice not in ("A", "B", "C"):
        choice=input("Please enter either A, B, or C\n").strip().upper()
    if choice == "A":
        path_A(state)
    elif choice == "B":
        print("Path B is coming soon!")
    else:
        path_C(state)


def path_A(state):
    print("You've decided to leave the Radio and look for your own way out.\nYou exit the cell and head towards the courtyard; You reach the courtyard and breathe in the fresh air\n")
    print("Suddenly, a basketball falls off its rack and bounces to the fence, making a rattling noise!\nThe horde from the prison hears this and starts rushing the courtyard door!\n")
    print("You can either go left to hide in the laundry room, or go right and gather resources in the infirmary...\n")

    path_a_choice=input("Which option do you choose (left or right)?: ").strip().lower()
    while path_a_choice not in ("left", "right"):
        path_a_choice=input("Please enter either left or right: ").strip().lower()
    if path_a_choice == "left":
        laundry_room(state)
    else:
        infirmary_path(state)


def laundry_room(state):
    state.scene = "laundry_room"
    save_game(state)
    print("You slip into the laundry room before the horde can catch you, but you hear a whimpering noise under a laundry cart...\nYou flip it over and find Sarah, the laundry worker!\n")
    print("'You scared me! I thought I was seriously done for! I was trying to get to the lab when I ran into the horde.\nI was so scared I ran here and hid inside the laundry cart' Sarah Says")
    print("Sarah points out a door leading to... The LAB!\n'This door leads to the lab, though I haven't gone through because it is notoriously squeaky and I saw zombies in the corridor' Sarah says")
    print("'I have a timer here that sets off a crazy loud alarm, but I just don't know where to place it...\nI was thinking we can either hide under a laundry cart and set the timer outside, drawing all the zombies to the courtyard and freeing up the path to the lab...'")
    print("'Or we could set the timer off here in the laundry room and run into the infirmary, where there's also a path to the lab that and zombies near it might drift towards the timer in here...\n What do you think we should do?'\n")
    print("Sarah hands you the timer...")
    add_item(state.inventory, "Timer")
    print()
    laundry_room_choice=input("You have the choice of setting off the timer in the laundry room, or setting it off outside.\nWhat do you choose (Laundry room or Outside)?: ").strip().lower()
    while laundry_room_choice not in ("laundry room", "outside"):
        laundry_room_choice=input("Please enter either laundry room or outside: ").strip().lower()  
    if laundry_room_choice == "laundry room":
        print("As you place the timer down, Sarah accidentally hits a washer and it makes a loud buzzing noise.\nThe horde storms the room and eats Sarah alive!")
    else:
        outside_path(state)
def infirmary_path(state):
    state.scene = "infirmary"
    save_game(state)
    print("You run into the infirmary and find bandages and vaporub.\nYou also see a big sign pointing you in the direction of the Lab! You run down the corridor but the entrance is locked with a puzzle...")
    #Someone needs to write a puzzle here for the user to get into the lab
    print("You made it inside the lab and find Dr.Kim! He informs you that there is only one vial left of the antidote. He hands it to you.\n") 
    add_item(state.inventory,"Antidote")
    
def outside_path(state):
    print("You place the timer outside and you quickly hide under a flipped over laundry basket\nYou hear zombies scurry past you for a while, but finally, the coast seems to be clear.")
    print("You and Sarah slowly open the Lab door and luckily there are no zombies.\nYou walk down the corridor and open the Lab door to find... Dr.Kim!\n")
    print("Dr.Kim informs you guys that only one antidote is left, and you will have to choose between the two of you...\nWithout hesitation you pull out a hidden shank and kill Sarah. You take the antidote for yourself and live happily ever after!")
    
# ------------------------------ PATH C ------------------------------

def path_C(state):
    """
    Handles the beginning of Path C, where the player travels towards the security room and encounters a prison guard.

    The player must decide whether to help the guard or abandon him.
    Their choice determines which functions are called next.

    Args:
        state: Current game state containing the player's progress and data.
    """
    state.scene = "security_room"
    save_game(state)

    print("\nYou decided to head towards the security room.")
    print("Carefully making your way, you head down the corridor.")
    print("Suddenly, with the choas, you hear someone shouting from behind a barricaded door barely holding together.")

    print("\n'HEY! YOU! STOP! STOP RIGHT THERE!'")
    print("A prison guard is pointing his flashlight towards you.")
    print("'I-I'm not letting anyone in unless I know you're not i-infected!'")

    print("\nSuddenly, a zombie starts banging against a nearby door!")
    print("The guard looks towards it and then snap right back at you.")

    print("'O-Okay, you don't look infected! L-Listen... I need your help! Distract that... thing while I open the door!'")

    # Asks the player if they want to help the guard or abandon 
    guard_choice = input("\nDo you help the guard or leave him behind? (help/leave): ").strip().lower()

    # Validate player's choice to ensure a valid response
    while guard_choice not in ("help", "leave"):
        guard_choice = input("Please enter either help or leave: ").strip().lower()

    # Call the correct function depending on player's response
    if guard_choice == "help":
        # If player responds with help
        help_guard(state)
        
    else:
        # If player responds with leave
        abandon_guard(state)



def help_guard(state):
    """
    Handles the choice where the player decides to help the guard.

    The player distracts the zombie, allowing the guard, to open the security room door. Miller then gives the player information about
    the emergency exit and the locked armory.

    The guard's survival status is updated, a security keycard is added to the player's inventory and the security puzzle begins.

    Args:
        state: The current game state containing the player's inventory and the guard's survival status.
    """
    print("\nYou quickly throw one of your shoes down the corridor.")
    print("The noise distracts the zombie long enough for the guard to open the door.")

    print("'Nice thinking! Get inside, quickly!'")

    print("\nYou enter the security room and the guard shuts the door.")

    print("'My name is Miller. I thought I was the only one here.'")
    print("'If we're going to survive, we need to get out of here.'")
    print("'The main entrance is completely filled with those things but there's an emergency exit near the security room.'")
    print("'Still, we need weapons and supplies if we're going to make it out long. I imagine there's more of them outside.'")

    print("'I've got a security keycard, but the armory is locked behind a keypad, and... I'm a transfer they haven't gave me the code in time.'")
    print("'There's a clue on the whiteboard. See if you can figure it out.'")

    # UPdate the game state to show that the guard is alive
    state.guard_alive = True

    # Adds the keycard to player's inventory
    add_item(state.inventory, "Security Keycard")

    # Continue to the security keypad puzzle
    security_puzzle(state)


def abandon_guard(state):
    """
    Handles the case where the player initially decides to abandon the guard.

    Player discovers that the entrance is locked and must decide whether to return and save Miller or leave him behind.

    If the player saves Miller, the help_guard function is called.
    Otherwise, Miller is marked as no longer alive and the player finds a spare security keycard before continuing to the puzzle.

    Arg:
        state: The current game state containing the player's inventory and the guard's survival status.
    """
    print("\nYou decide that helping the guard is too risky.")
    print("You run towards the security room's side entrance.")

    print("Unfortunately, the door is locked.")
    print("You hear the guard shouting:")
    print("'WAIT! I CAN HELP YOU GET INSIDE!'")

    print("\nYou turn around and see the zombie breaking through the door. It wont hold soon.")

    # Asks the player if they want to return and save the guard
    choice = input("Do you go back and save the guard? (yes/no): ").strip().lower()

    # Validate the player's response
    while choice not in ("yes", "no"):
        choice = input("Please enter yes or no: ").strip().lower()

    # If the player returns, storyline goes through the guard rescue
    if choice == "yes":
        help_guard(state)
    else:
        print("\nYou leave Miller behind.")
        print("The door snaps with screams being followed shortly")

        # Update game state to show that guard is no longer alive
        state.guard_alive = False

        print("\nYou search the security room for another entrance.")
        print("Luckily, you find a spare security keycard on a desk.")

        # Adds the spare card to the player's inventory
        add_item(state.inventory, "Security Keycard") # Kinda useless story wise i will fix later -alejandro

        # Continue to the security keypad puzzle
        security_puzzle(state)


def security_puzzle(state):
    """
    Handles the security keypad puzzle required to access the armory supplies

    The player must use the clues on the whiteboard to work out the code.

    The correct code is 4213. Once the correct code is entered, the armory function is called.

    Args:
        state: The current game state used to save the player's location and progress.
    """
    state.scene = "security_room"
    save_game(state)
    print("You approach the armory keypad.")
    print("A whiteboard nearby contains a handwritten clue:")

    print("\n'The code has four digits.'")
    print("'The first digit is the number of security cameras.'")
    print("'The second digit is the number of guards on duty.'")
    print("'The third digit is the number of exits in this room.'")
    print("'The final digit is the number of doors in the armory.'")

    print("\nYou look around and notice:")
    print("- 4 security cameras")
    print("- 2 guards listed on the duty board")
    print("- 1 exit")
    print("- 3 armory doors")

    print("\nWhat is the security code?")

    # Keep the keypad locked until the player enters the right code
    locked = True
    while locked==True:
        code = input("Enter the four-digit code: ").strip()

        # check if the code entered matches the right set of numbers
        if code == "4213":
            print("\nBEEP! ACCESS GRANTED!")
            print("The armory door unlocks.")
            break

        else:
            print("ACCESS DENIED!")
    armory(state)


def armory(state):
    """
    Handles the player inside the armory

    The player discovers a baton and a medkit, which are added to the inventory.

    A zombie then breaks into the security room, triggering an enemy encounter. 
    Dialogue changes depending on whether if the guard is alive.

    Args:
        state: The current game state containing the player's inventory and the guard's survival status.
    """
    state.scene = "armory"
    save_game(state)

    print("You enter the armory and find a baton and medkit.")

    # edit to make it so you can decide to pick it up or not, I will add this later -alejandro
    add_item(state.inventory, "Security Baton")
    add_item(state.inventory, "Medkit")

    print("\nYou collect a security baton and a medical kit.")

    # Dialogue dependant if the guard is alive
    if state.guard_alive:
        print("'Jesus, almost nothing is here.'")

    print("Suddenly, you hear a loud crash behind you!")
    print("A zombie has broken through the security room entrance!")

    if state.guard_alive:
        print("\n'I'LL HOLD IT OFF!' Miller shouts.")
    else:
        print("\nYou are not alone. The zombie starts approaching you!")

    # Zombie encounter start
    enemy_encounter(state)


def enemy_encounter(state):
    """
    Handles the player's encounter with the zombie after leaving the armory.

    The player must choose between fighting the zombie using the security
    baton or escaping towards the emergency exit.

    If the player does not have a baton, the outcome depends on whether
    Miller is alive. Miller can protect the player but may be bitten.

    After the encounter, the use_medkit function is called.

    Args:
        state: The current game state containing the player's inventory
               and Miller's survival status.
    """

    print("The zombie is approaching quickly!")

    print("A). Fight the zombie using your security baton.")
    print("B). Run towards the emergency exit.")

    # Asks the player if they are going to fight or escape
    choice = input("\nWhat do you choose (A or B)?: ").strip().upper()

    # validates palyer's response
    while choice not in ("A", "B"):
        choice = input("Please enter either A or B: ").strip().upper()

    # If they player choose to fight
    if choice == "A":

        # Checks if the baton is in the palyer's inventory
        if "Security Baton" in state.inventory: # I know this is redundant I will figure out an option for a choice that if you want to pick an item up -Alejandro
            print("\nYou swing the security baton at the zombie.")
            print("After several strikes, the zombie collapses.")

            # The guard helps the player defeats the zombie if he is alive
            if state.guard_alive:
                print("Miller helps you finish off the zombie.")
        else:
            print("\nYou have no weapon to defend yourself!")

            # Guard protects the player but dies during the struggle
            if state.guard_alive:
                print("Miller pushes the zombie away and saves you.")
                print("However, the zombie bites Miller during the struggle.")
                print("Miller collapses.")

                # Update guard's survivial status to not be alive
                state.guard_alive = False
            else:
                # Player must escape the zombie without the guard's help
                print("You desperately struggle to escape the zombie.")
                print("You manage to slam a door between yourself and the zombie.")

    else:
        #Player picks to run towards the exit
        print("\nYou sprint towards the emergency exit.")

        # if the guard is alive he will help the player
        if state.guard_alive:
            print("Miller holds the door open while you escape.")
            print("He follows closely behind you.")
        else:
            print("You slam the emergency door shut behind you.")

    # Continues to the medkit function
    use_medkit(state)

def use_medkit(state):
    """
    Handles the player's decision about if they use the medkit on guard

    If the player has a medkit and the guard is alive, they can choose to give it to him or keep it for themselves.

    If the guard is no longer alive, the player keeps the medkit.

    The function then updates the current scene, saves the game and continues to the security_exit function

    Args:
        state: The current game state containing the player's inventory and guard's survival status.
    """

    # Check if the player has a medkit in the inventory
    if "Medkit" in state.inventory:  # I know this is redundant I will figure out an option for a choice that if you want to pick an item up -

        #If the guard is alive, then allow the player to decide to heal them or not.
        if state.guard_alive:
            print("\nYou notice Miller has been injured.")
            print("'I think I twisted my ankle...'")

            choice = input("Do you give Miller your medkit? (yes/no): ").strip().lower()

            # Response validation or not
            while choice not in ("yes", "no"):
                choice = input("Please enter yes or no: ").strip().lower()

            # Give the guard the medkit and remove it from their inventory
            if choice == "yes":
                print("\nYou hand Miller the medkit.")
                print("'Thanks. I owe you one.'")
                remove_item(state.inventory, "Medkit")
            # If player refuses to, player keeps it to themselves
            else:
                print("\nYou decide to keep the medkit for yourself. You might need it later since you are missing a shoe.")
                print("'I... I understand.'")
        else:
            # If the guard is not alive the player keeps the medkit
            print("\nYou keep the medkit for yourself.")
            print("You might need it later.")

    print("\nYou continue towards the emergency exit.")

    # Display different dialogue depending on whether the guard survived 
    if state.guard_alive:
        print("Miller accompanies you.")
        print("'We're almost there.'")
    else:
        print("You push through you can taste freedom.")

    # Update current scene and save the player's progress
    state.scene = "security_exit"
    save_game(state)

    #Towards ending of path C
    security_exit(state)



def security_exit(state):
    """
    Handles the final escape and ending for Path C.

    The ending depends on whether the guard survived.

    If the guard is alive, the player escapes alongside him.
    If not, the player escapes the prison alone.

    Args:
        state: The current game state containing the guard's survival status and player's progress
    """
    print("\nPATH 3 ENDING")

    # Checks if the guard is alive to dsipaly the appriate ending
    if state.guard_alive:
        print("You and Miller make your way towards the prison's emergency exit.")
        print("Together, you manage to escape the prison.")
        print("'We actually made it...' Miller says.")
        print("You leave the prison behind and head towards safety.")
    else:
        print("You make your way towards the prison's emergency exit alone.")
        print("You look at the sky feeling relieved.")
        print("Despite everything, you manage to escape the prison.")

    # Display finial end messages
    print("\nENDING: ESCAPE FROM THE PRISON")
    print("You have successfully completed Path 3!")
    print("THE END.")

    state.scene = "path_3_ending"
    save_game(state)

SCENES = {
    "start": path_choice,
    "path_a": path_A,
    "laundry_room": laundry_room,
    "infirmary": infirmary_path,
    "outside": outside_path,

    # Path C
    "security_room": path_C,
    "armory": armory,
    "security_exit": security_exit,
    "path_3_ending": security_exit,
}
def main():
    state = load_game()     # state = load_game() is currently on 'None' for testing paths (turned off temporarily for testing.)
    if state is None:
        start_story()
        state = GameState()
    SCENES[state.scene](state)

if __name__ == "__main__":
    main()
