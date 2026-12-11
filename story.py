
import os
from inventory import add_item, remove_item, show_inventory
from SaveSystem import GameState, save_game, load_game, SAVE_FILE, log_event
from path_b import path_b, vents, sewers, emergency_exit, rooftop, tunnel_daniel
from path_c import path_c, armory, security_exit, security_puzzle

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
        path_b(state)    
    else:
        path_c(state)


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
    print("You run into the infirmary and find bandages and vaporub.\nYou also see a big sign pointing you in the direction of the Lab! You run down the corridor but the entrance is locked...")
    print("You bash the lock and have made it inside the lab and find Dr.Kim! He informs you that there is only one vial left of the antidote. He hands it to you.\n") 
    add_item(state.inventory,"Antidote")
    
def outside_path(state):
    print("You place the timer outside and you quickly hide under a flipped over laundry basket\nYou hear zombies scurry past you for a while, but finally, the coast seems to be clear.")
    print("You and Sarah slowly open the Lab door and luckily there are no zombies.\nYou walk down the corridor and open the Lab door to find... Dr.Kim!\n")
    print("Dr.Kim informs you guys that only one antidote is left, and you will have to choose between the two of you...\nWithout hesitation you pull out a hidden shank and kill Sarah. You take the antidote for yourself and live happily ever after!")
    


SCENES = {
    "start": path_choice,
    "path_a": path_A,
    "laundry_room": laundry_room,
    "infirmary": infirmary_path,
    "outside": outside_path,
    "path_b": path_b,
    "path_b_vents": vents,
    "path_b_sewers": sewers,
    "path_b_emergency_exit":emergency_exit,
    "path_b_rooftop": rooftop,
    "path_b_tunnel_daniel": tunnel_daniel,

    # Path C scenes
    "security_room": path_c,
    "armory": armory,
    "security_exit": security_exit,
    "path_3_ending": security_exit,

}
def main():    #saves the game system when checkpoint is reached or mid-way through the game
    state = load_game()   
    if state is None:
        log_event("GAME_START" , "new game was started..")
        start_story()
        state = GameState()
    else:
        print("Resuming saved game...\n")

    try:
        SCENES[state.scene](state)

    except(KeyboardInterrupt, EOFError):
        print("\nGame stopped. Progress saved to last checkpoint..")
        return

        #Story reaches ENDING, so deletes that run and automatically restarts game
    log_event("GAME_END", "Ending has been reached")
    if os.path.exists(SAVE_FILE):
        os.remove(SAVE_FILE)

if __name__ == "__main__":
    main()
