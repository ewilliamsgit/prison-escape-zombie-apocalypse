"""Path B --> Callout to escape with cellmate (George)"""
from inventory import add_item, remove_item, show_inventory
from SaveSystem import save_game, log_event


def path_b(state):
    """George hands Flashlight to you. Choice of vents or sewers"""

    state.scene = "path_b"
    save_game(state)

    #Beginning; calling out to George (first item exchange)
    print("\nBold choice...with the cell door open, you call out in hopes that another cellmate may answer.\n\nA voice murmuring behind you, a short figure introduces himself as George.\nGeorge reaches into his pocket to grab something.\n\nA flashlight! Perfect. He hands it to you.\n")
    add_item(state.inventory,"Flashlight")
    print("\nGeorge offers to take a vent by the top bunk to your left or squeeze through the manhole beneath you.")
    print()

    path_b_choice=input("Will you crawl through the vents or scavenge through the sewers? (vents or sewers): ").strip().lower()
    print()
    while path_b_choice not in ("vents", "sewers"):
        path_b_choice=input("Invalid option, please select vents or sewers: ").strip().lower()
    if path_b_choice == "vents":
        vents(state)
    elif path_b_choice == "sewers":
        sewers(state)


def vents(state):
    """Combination puzzle (6-digit; 3 attempts. Flashlight dies. Choice: 'left' or 'right'"""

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
        log_event("SUCCESS","Vent Gate - SUCCESS")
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
        log_event("CHALLENGE_ATTEMPT", "Vent Gate - Fail")
        print("The lock jams and your combination no longer takes your inputs.\n\n")
        print("'YOU IDIOT, LOOK WHAT YOU'VE DONE!!', George yells.\n\nA creature comes crawling towards you both...\n")
        print("GAME OVER. Whomp Whomp...\n")
        
#Rooftop introduction
def rooftop(state):
    """Helicopter arrives to roof, zombie horde chasing both characters. Sacrifice yourself or George"""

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
    """Hotwire bus puzzle (3 tries). Succes leads to crowbar fight and escape. Fail leads to death"""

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

# != is used for checking digits
    while wires != "redwhiteblue" and tries < 3:
        wires = input("You manage to make spark, but the bus wont start. Try again.\n ").strip().lower()
        tries += 1 

    if wires == "redwhiteblue":
        log_event("CHALLENGE_ATTEMPT", "Bus wires - SUCCESS")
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

    else:
        log_event("CHALLENGE_ATTEMPT", "Bus wires - FAIL")
        print("\nThe wires fuzz and shocks your hand..\n")
        print("The loud noise from your shriek causes a horde of zombies to rush out the emergency door.\n")
        print("As you and George sprint towards the forest, the horde corners you...\n")
        print("You were so close...GAME OVER\n")    


    
        

def sewers(state):
    """Meeting Officer Daniel who leads you if you trade flashlight for map"""

    state.scene = "path_b_sewers"
    save_game(state)

    print("You manage to slip through the manhole and a funky smell fills your nostrils.\n\nYuck, you're really in a sewer tunnel right now.\n\nYou flip your flashlight on.")
    print("You hear heavy breathing from a maintenance area up ahead..\n")
    print("Another man pacing up and down the sewer tunnel walls...one sleeve up and the other down.\n\n")
    print("'Relax, relax....I'm Officer Daniel. I'm not one of those creatures...'\n\n")

    print("'I've been down here for 3 weeks now...I've managed to make a full-fledged map but its dark down here..'\n\n")
    print("'I'll give you this map, but I'll need that light you got there, I'll even help you out..'\n\n")
    tunnel_daniel(state)
#Choice: Will you trade or keep the flashlight?

def tunnel_daniel(state):
    """Officer Daniel leads the way, but turns into a zombie. Fight back or use George as shield"""

    state.scene = "path_b_tunnel_daniel"
    save_game(state)

    choice_trade = input("Will you trade Officer Daniel your flashlight for the map? (trade or deny): ").strip().lower()
    while choice_trade not in ("trade","deny"):
       choice_trade = input("Not a valid option, please select 'trade' or 'deny': ").strip().lower()


    if choice_trade == "trade":
        print("'Fine...don't waste the battery', you say.\n")
        print("He catches it with his left hand, his other hand pressed tightly to his chest...how odd.\n\n")
        remove_item(state.inventory, "Flashlight")
        add_item(state.inventory, "Map")
        show_inventory(state.inventory)


        print("\n'Stay right behind me, I move pretty quick', Officer Daniel warns you\n")
        print("'In a couple meters, we turn left and then we'll have a couple more turns...the Officer continues'\n\n")
        

        print("\nAs you go deeper into the tunnels, Officer Daniel keeps coughing and taking breaks...\n")
        print("You and George glance at eachother and whisper, 'Something is wrong with this guy...'\n")

        #Flashlight dies
        print("'Oh my god...no, not right now...THIS CANT BE HAPPENING!' Officer Daniel panics\n\n")
        print("He drops the flashlight and pulls his right sleeve up, scratching it frantically...\n\n")
        print("The breaths turn into hisses..His head jerks rapidly as he directs his gaze at you...\n\n")
        print("OFFICER DANIEL STARTS CHARGING AT YOU BOTH!!\n")

#Decision: Will you block with George or put a fight?
        choice_daniel = input("Will you use George as a shield, or fight back? (fight or shield): ").strip().lower()
        while choice_daniel not in ("fight","shield"):
            choice_daniel = input("Not a valid answer, please choose 'fight' or 'shield: ").strip().lower()


        if choice_daniel == "fight":
            print("You throw a left hook, but Officer Daniel weaves it, and sinks his teeth into your thigh.\n\n")
            print("YOWCHH! You yell in agony..\n\n")
            print("You bash his head with hammer fists to knock him unconscious, but its too late..you'll turn soon.\n\n")
            print("As your vision blurs, your skin turns pale and you start to lose muscle control..\n\n")
            print("You turn into one of them..still wondering if George would make it out.\n")
            print("So much for being a hero...GAME OVER\n")



        elif choice_daniel == "shield":
            print("\nYou grab George's wrist and hold him in front of you as Officer Daniel paces at you both..\n\n")
            print("'I-I-I'm sorry m-man...I j-just met you and I have to see my family..', you say apologetically")
            print("'WHAT ARE YOU DOING MAN!', George yelps as Officer Daniel pounces on him.\n\n")
            print("You make a run for it, leaving the flashlight behind, map still in your hand..\n\n")
            print("After about 30 minutes of running, you reach a storm drain and climb out...\n\n")
            print("The air, chilly, but the smell of funk gone and still clamping onto Officer Daniel's map.\n\n")

            show_inventory(state.inventory)
            print("\nYou're long from safe, but you've made it this far... The end?\n")
            


    elif choice_trade == "deny":
        print("\n'Fine, that's really stupid if you ask me', Officer Daniel scoffs.\n")
        print("Officer Daniel starts to jog the opposite way...\n")
        print("You and George stay stationary, confused by the childish act...\n")
        print("Both of you guys try to find any source of an exit until the battery dies 15 minutes later..\n\n")
        print("Approaching you both from behind, sounds of water splashing and hands that tug you down...\n\n")
        print("GAME OVER...Should have taken that map..")





    

