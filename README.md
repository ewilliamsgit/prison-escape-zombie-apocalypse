#
## Eric Williams: My Contributions

This was a 4-person team project for CYSE 130 at George Mason University. My work included:

- **Debugging story paths:** fixed broken imports so Path C loaded, fixed the sewers route
  that ended the game early, and fixed an infinite recursion bug in the trade/deny choice
- **Checkpoint save/resume:** the game resumes from the last checkpoint if closed midway,
  and resets after reaching an ending
- **Cybersecurity Pack integration:** added audit logging (timestamped events for game
  start/end, saves, loads, and puzzle attempts) and SHA-256 save-file tamper detection
- **Version control:** resolved merge conflicts, restored files lost during a merge, and
  managed changes through GitHub pull requests
  
Prison Escape: Zombie Apocalypse Game
**CYSE 130 Final Project**

Welcome to our text-based adventure game coded in Python! You wake up in an open jail cell during a zombie apocalypse and must find your way out alive... hopefully. Your choices decide who lives, who you meet, which items you carry, and how you escape.

## Contributing Members

| Name | Role |
|---|---|
| Johan Jefferson | Role 1 (Core Engine + Integration) |
| Dhelcy Mensah | Role 1 (Core Engine + Integration) |
| Eric Williams | Role 2 (Story + Gameplay Systems) |
| Alejandro Herrera | Role 3 (Challenges + Cybersecurity) |

## How to Run Prison Escape

1. Install Python 3.
2. Download the repository as a ZIP file and choose "Extract All" into a folder.
3. Open a terminal in the project folder (VS Code, etc.) and run:
   ```
   python main.py or story.py
   ```

### Saving Mechanics
- Progress saves automatically at each checkpoint.
- If you stop or pause the game midway, the next run resumes where you left off.
- Once you reach an ending, the save is wiped so you can start a fresh game.

## Game Features

- 3 story paths that branch from an introductory scene
- Different endings (win, game over, "the end?", etc.) based on your decisions
- 6 NPCs that guide decisions and dialogue
- Inventory system (add, remove, and display items)
- Puzzles and enemy encounters
- Input validation that prevents crashes
- Audit log of saves, loads, and puzzle attempts

## Paths and Endings
> **Warning:** contains spoilers!

### Path A: Find your way out
Explore outside your cell toward the courtyard, then either hide in the laundry room with Sarah or search the infirmary, where you must crack the lab keypad code to reach Dr. Kim. Dr. Kim has the last antidote, so reaching him is vital.

**Endings:** multiple, but the ideal ending is getting the last antidote.

### Path B: Call out to your cellmate (George)
You call out for help, and a short man named George tags along with a flashlight.
- **Vents:** crawl through the vent above your bunk and solve a gate puzzle. The flashlight dies and you drop down to choose the emergency exit or the rooftop. The emergency exit forces you to solve a hotwire bus puzzle, and the rooftop forces you to decide whether to sacrifice yourself or George.
- **Sewers:** drop down the manhole and meet Officer Daniel, who offers his map for your flashlight. He is hiding a bite, and you must escape him when he turns into a zombie.

**Endings:** multiple, but the main ones are sacrificing George to escape and using him as a shield against the zombies.

### Path C: Run to the security room for supplies and weapons
Help or abandon the security guard (Miller), crack the armory keypad, fight or run from the zombie, then escape through the emergency exit.

**Endings:** escape with Miller, or escape alone (your choice at the beginning decides the outcome).

## Locations and Major Events

1. **Courtyard:** a basketball drops off the rack, causing a zombie rush that forces you to run left or right.
2. **Laundry Room:** you find Sarah hiding and choose where to set off the Timer (a distraction).
3. **Infirmary and Lab:** you gather supplies and solve the lab keypad puzzle to reach Dr. Kim and the last antidote.
4. **Vents:** a locked gate puzzle blocks your escape.
5. **Sewers:** Officer Daniel proposes a flashlight-for-map trade, and he's hiding something... a zombie bite.
6. **Rooftop:** a rescue helicopter arrives, but only one of you can grab the rope.
7. **Emergency Exit and Bus:** you have to hotwire a bus as zombies rush toward you.
8. **Security Room and Armory:** you help the guard (Miller), crack the security keypad, and fight the zombies.

## NPCs

| NPC | Where they appear | What they do |
|---|---|---|
| **Sarah** (laundry room worker) | Laundry Room (Path A) | Gives you the Timer and suggests where to use it |
| **Dr. Kim** | Lab (Path A) | Has the last antidote and gives it to you |
| **George** (cellmate) | Cell (Path B) | Gives you the Flashlight, and your choices decide if he survives |
| **Officer Jimmy** | Rooftop (Path B) | Flies the rescue helicopter, but only one person can reach his rope |
| **Officer Daniel** | Sewers (Path B) | Trades his Map for your Flashlight, then turns into a zombie |
| **Miller** (guard) | Security Room (Path C) | Asks for help, and if saved, he fights alongside you and escapes with you |

## Inventory Items

1. **Timer:** sets off an alarm to distract the zombies and clear the path to the lab.
2. **Antidote:** the cure for zombie bites, and the goal of Path A.
3. **Bandages:** their count is a clue in the lab keypad puzzle.
4. **VapoRub:** a medical supply picked up before you reach the lab.
5. **Flashlight:** lights dark areas, mainly in Path B (vents and sewers).
6. **Map:** guides you out of the sewers.
7. **Crowbar:** a weapon for knocking zombies off the bus as it drives.
8. **Security Keycard:** gives access to the security area (weapons and supplies).
9. **Security Baton:** a weapon for fighting the zombie in Path C.
10. **Medkit:** keep it for yourself or heal Miller's injury.

## Challenges

1. **Lab Keypad** (Infirmary, Path A): enter the supply count in order (masks, gloves, bandages) from the supply sheet.
   - **Success:** the lab opens and you reach Dr. Kim.
   - **Failure:** "Combination failed!" and you try again.
2. **Vent Gate Code** (Vents, Path B): enter the six-digit code based on clues from the sticky note.
   - **Success:** the gate opens.
   - **Failure:** three fails and the zombies rush you (game over).
3. **Bus Hotwire** (Emergency Exit, Path B): enter the wire colors in order based on the riddle.
   - **Success:** the bus starts and you escape.
   - **Failure:** three fails and the zombies chase you (game over).
4. **Armory Keypad** (Security Room, Path C): solve a four-digit code by counting your surroundings (cameras, guards, exits, doors).
   - **Success:** the armory opens and you get the baton and medkit.
   - **Failure:** "ACCESS DENIED" and you try again.
5. **Zombie Encounter** (Armory, Path C): fight the zombie with your baton or run toward the exit.

## Cybersecurity Pack

Our game includes 3 features that form the Cybersecurity Pack:

1. **Input validation:** every prompt re-asks on invalid input, and `try/except` lets the player quit midway without a crash.
2. **Audit logging:** security events (game start/end, saves, loads, and puzzle attempts) are written with timestamps to `audit_log.txt`.
3. **Save/load tamper check:** each save stores a SHA-256 hash of the game state. On load, the hash is checked again, and if the save file was edited, the game rejects it and starts a new game.

**Example test run (`audit_log.txt`):**
```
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
```

## Flowchart

![Story flowchart](docs/flowchart.png)

## AI Notice

Our team used Claude (AI) to help with debugging, the save/resume logic for the Cyber Pack, and for reorganizing the README. The idea and story features were developed by the team, and all changes were tested and reviewed by contributing team members.

---

Thank you, and we hope you enjoy our game!
