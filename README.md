**Prison Escape: Zombie Apocalypse Game (CYSE Capstone Final Project)
Welcome to the text-based adventure game coded in Python! You wake up in an open jail cell during a zombie apocalypse and must find your way out and alive .... hopefully. Your choices dictate who lives, who you'll meet, different items you carry along, and how you go about escaping.

CONTRIBUTING MEMBERS

Johan Jefferson: Role 1 (Core Engine + Integration)

Dhelcy Mensah: Role 1 (Core Engine + Integration)

Eric Williams: Role 2 (Story + Gameplay Systems)

Alejandro Herrera Role 3: (Challenges + Cybersecurity)


HOW TO RUN 'PRISON ESCAPE'

1) Install Python 3
2) Download the repository through a ZIP file ('Extract All' into designated folder)
3) Open your preferred terminal in the project portfolio (VSCode, etc.) and run it in 'main.py' or 'story.py'

SAVING MECHANICS

-At each checkpoint, progress saves automatically
-If you stop / pause the game midway, the following one will resume where you left off
-Once you reach the end, the save is wiped and you can rerun a fresh game

IMPORTANT GAME FEATURES

-3 story paths that branch from an introductory scene
-Different ways the game ends (win, game over, the end?, etc.) based on decisions you make
-6 different NPC's to guide decision-making and dialogue
-Inventory system (add, remove, and display inventory)
-Puzzles and enemy encounters
-Input validation that prevents crashes
-Audit log for attempts and puzzle results


PATHS / ENDINGS (Warning: CONTAINS SPOILERS)
1) Path A --> Find your way out
   
-Exploring outside of your cell towards the courtyard, hide either in the laundry room with Sarah or search the infirmary (where you must crack a Lab Keylab code to reach Dr. Kim)
-Dr. Kim has the last antidote, so it is vital you reach him (ENDING: Multiple, but the ideal ending is getting the last antidote)

2) Path B --> Call out to your cellmate (George)
   
-You call out in hopes for a response and a short man named George tags along with a flashlight in his hand. You can choose to crawl through the vent on top of your bunk with him and solve a gate puzzle, which results in your flashlight dying and causing you to drop through the vent and choose the emergency exit route or rooftop scene. Choosing the emergency exit forces you to solve a hotwire bus puzzle to escape, and the rooftop scene forces you to decide sacrificing yourself or George.

-Deciding to drop down the manhole into the sewers forces interaction with Officer Daniel. He proposes a trade between the map for the flashlight. He is covering a bite, and you must escape him when he turns into a zombie.
-Ending: There are multiple, but the main ones are sacrificing George to escape and using him as a shield against the zombie encounters

3) Path C --> Run towards the security room to gather supplies and weapons

-You can help or abandon the security guard (Miller), crack the armory keypad towards the security room, fight or run from the zombies, and then escape through the emergency exit
-Ending: Escape with Miller, or escape alone (choice at beginning decides outcome)


LOCATIONS & MAJOR EVENTS

1) Courtyard: At the courtyard, a basketball dropping off the rack causes a zombie rush and prompts you to run left or right
2) Laundry room: you see Sarah hiding and choose where to set the Timer (distractor)
3) Infirmary & Lab: you gather supplies, solve the lab keypad puzzle, all in hopes to reach the last antidote Dr. Kim has
4) Vents: a locked gate puzzle in the vents block you from finding an escape
5) Sewers: Officer Daniel proposes a flashlight for map trade and is hiding something....a zombie bite
6) Rooftop: A safety helicopter arrives, but only one of you can run and latch onto the rope
7) Emergency Exit + Bus: You are forced to hotwire a bus as zombies rush towards you
8) Security Room & Armory: You help the guard (Miller), crack the security keypad, and fight the zombies



NPC LIST

-Sarah (Laundry Room worker) -->
-Dr. Kim -->
-George (Cellmate) -->
-Officer Jimmy -->
-Officer Daniel -->
-Miller (Guard) -->


INVENTORY ITEMS

1) Timer - Used to set off alarm and distract zombies (clears laboratory pathway)
2) Antidote - The goal of path A. The cure to zombie bites
3) Bandages - Used as a clue count in the keypad code puzzle
4) VapoRub - Collected medical supply tool picked up before arriving to the lab
5) Flashlight - Light dark areas primarily in Path B (vents & sewers)
6) Map - Guides you out of the sewers 
7) Crowbar - Weapon used to knock zombies hanging on bus ledge (moving vehicle)
8) Security Keycard - Provides access to security room (weapons & supplies)
9) Security Baton - Weapon used to fight zombie in Path C
10) Med Kit - Can keep it for yourself or heal Miller's injury


CHALLENGES 

1) Lab Key (Infirmary scene; A) -Enter the supply count in order (Masks, gloves, bandages) from the supply sheet
2) Vent Gate code (Path B) - Enter the six digit code based on clues from the sticky note (three fails = zombies rush you)
3) Bus Hotwire (Emergency Exit; B) - Entire wire colors in order based on riddle (three failures = game over, zombies chase you)
4) Armory Keypad (Security Room; C) - Solve a four digit code based on counting surroundings (guards, exit, cameras, doors)
5) Physical Encounter with Zombie (Armory; C) - Fight the zombie with your baton or run towards exit

   
CYBERSECURITY PACK DISPLAY (Audit Log)
*our game consists of 3 functions that form the 'cybersecurity pack': input validation, audit logging, and save/load tamper check

Example test run)
''' 
2026-12-11 17:57:39 - GAME_START - new game was started..
2026-12-11 17:57:43 - SAVE_ATTEMPT - SUCCESS -Scene=security_room
2026-12-11 17:57:49 - LOAD_ATTEMPT - SUCCESS
2026-12-11 17:57:49 - SAVE_ATTEMPT - SUCCESS -Scene=security_room
2026-12-11 17:57:55 - SAVE_ATTEMPT - SUCCESS -Scene=security_room
2026-12-11 17:57:59 - CHALLENGE_ATTEMPT - Armory keypad - FAIL
2026-12-11 17:58:02 - CHALLENGE_ATTEMPT - Armory Keypad - SUCCESS
2026-12-11 17:58:02 - SAVE_ATTEMPT - SUCCESS -Scene=armory
2026-12-11 17:58:05 - SAVE_ATTEMPT - SUCCESS -Scene=security_exit
2026-12-11 17:58:05 - SAVE_ATTEMPT - SUCCESS -Scene=path_3_ending
2026-12-11 17:58:05 - GAME_END - Ending has been reached..
'''



#Flowchart

[the text people see](the-link-goes-here) 

AI NOTICE:
Our team used Claude (AI) to efficiently navigate through debugging issues and assist with save/resume logic for the Cyber Pack component. Idea and story mode features were developed by the team and changes were tested/reviewed by contributing team members.

Thank you, and we hope you enjoy our game!

**








