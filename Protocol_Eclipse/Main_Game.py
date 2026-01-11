# Name: Christopher Neville
# Student Number: 101372372

import sys
import random
import Game_Module as window
from random import randint

Question = dict[str, object]

def Intro(Gametitle: str) -> None:
    print(f"""
Welcome to {Gametitle} 
    In this game you along with your crew will have to survive in a space ship while on a mission, gathering materials and fending for your lives to survive. Get ready to make critical decisions in order to keep you and your crew alive. """)
    
    infochoice = input("Would you like to know more about the mission and how you got here? (Y/N): ")

    if infochoice.lower() == "y":
        print("""Mission Briefing:Protocol Eclipse
...The year is 3275 and humans are running out of supplies.
They sent you and your crew on the starship Eclipse to go find a solution.
Through dangerous territory there will be space pirates, cosmic storms, meteors.
Good luck...""")
    else:
        pass

def SplashScreen() -> None:
    window.open_surface("Protocol: Eclipse")
    window.fill_surface(66,33,54)

def BorderText() -> None:
    window.draw_text((255, 255, 255), "Welcome to Protocol: Eclipse", 170)
    
    #640 x 480

    #Outer layer
    window.draw_line((25, 150), (615, 150), (255, 255, 255), 3) #top
    window.draw_line((25, 230), (615, 230), (255, 255, 255), 3) #bottom
    window.draw_line((20, 225), (20, 155), (255, 255, 255), 3) #left
    window.draw_line((25, 150), (25, 155), (255, 255, 255), 3) #top left
    window.draw_line((25, 155), (20, 155), (255, 255, 255), 3)
    window.draw_line((25, 230), (25, 225), (255, 255, 255), 3) #bottom left
    window.draw_line((25, 225), (20, 225), (255, 255, 255), 3)
    window.draw_line((620, 225), (620, 155), (255, 255, 255), 3) #right
    window.draw_line((615, 150), (615, 155), (255, 255, 255), 3) #top right
    window.draw_line((615, 155), (620, 155), (255, 255, 255), 3)  
    window.draw_line((615, 230), (615, 225), (255, 255, 255), 3) #bottom right
    window.draw_line((615, 225), (620, 225), (255, 255, 255), 3)  

    #Inner Layer
    window.draw_line((30, 155), (610, 155), (255, 255, 255), 3) #top
    window.draw_line((30, 225), (610, 225), (255, 255, 255), 3) #bottom
    window.draw_line((25, 220), (25, 160), (255, 255, 255), 3) #left

    window.draw_line((25, 160), (30, 160), (255, 255, 255), 3) #top left
    window.draw_line((30, 160), (30, 155), (255, 255, 255), 3)

    window.draw_line((30, 225), (30, 220), (255, 255, 255), 3) #bottom left
    window.draw_line((30, 220), (25, 220), (255, 255, 255), 3)


    window.draw_line((615, 220), (615, 160), (255, 255, 255), 3) #right
    
    window.draw_line((610, 155), (610, 160), (255, 255, 255), 3) #top right
    window.draw_line((610, 160), (615, 160), (255, 255, 255), 3)

    window.draw_line((610, 225), (610, 220), (255, 255, 255), 3) #bottom right
    window.draw_line((610, 220), (615, 220), (255, 255, 255), 3)


    window.hold_surface(3000)

def ClassSelect() -> tuple[int, str, int]:
    Classes = ["Starship Captain", "Galactic Merchant", "Scientist", "Void Marine" ]
    while True:
        try:
            ClassChoice = int(input(
                """Firstly, what class would you like to be?
    1. Starship Captain - A trained pilot, trained in navigation and aerial movements
    2. Galactic Merchant - A trader who's good at the trades and resource management
    3. Scientist - A researcher educated in alien biology and technology
    4. Void Marine - Trained soldier from the Galactic Frontier Corps
    What is your choice? (1-4): """
            ))
            if 1 <= ClassChoice <= 4:
                
                if ClassChoice == 2:
                    credits = 999999 
                    print("Congrats! You got the MARKET SAVVY BUFF!")
                else:
                    credits = 999999
                return credits, Classes[ClassChoice - 1], ClassChoice
            else:
                print("Invalid choice. Please enter a number from 1 to 4.")
        except:
            print("Invalid input. PLEASE enter a number from 1 to 4.")

def StartingLocationSelect() -> str:
    Locations = ["Nova station", "Keppler Outpost", "Eclipse Dockyards"]
    valid_location = False
    while not valid_location:
        LocationStr = input(
            """Where would you like to start your mission?
    1. Nova station - A massive orbital hub near the home star
    2. Keppler Outpost - Colony on the edge of explored space
    3. Eclipse Dockyards - Hidden shipyard built in an asteroid belt

    What is your choice? (1-3): """
        )
        if LocationStr.isdigit():
            LocationChoice = int(LocationStr)
            if 1 <= LocationChoice <= 3:
                LocationName = Locations[LocationChoice - 1]
                valid_location = True  # post condition
            else:
                print("Invalid choice. Please enter a number from 1 to 3.")
        else:
            print("Invalid input. Please enter a number from 1 to 3.")

    
    return LocationName

def DepartureDateSelect() -> tuple[int, str]:

    Phases = ["Perihelion Phase (Early Year)", "Solar Minimum (Mid Year)", "Meteor Season (Late Year)", "Solar Maximum (End Year)"]

    valid_departure = False
    while not valid_departure:
        DepartureStr = input(
            f"""Your first task is to pick a date of departure. 
    Note that depending on when you start, there will be different circumstances. 
    1. Perihelion Phase (Early Year)
    2. Solar Minimum (Mid Year)
    3. Meteor Season (Late Year)
    4. Solar Maximum (End Year)

    When would you like to start? (1-4): """
        )
        if DepartureStr.isdigit():
            DepartureChoice = int(DepartureStr)
            if 1 <= DepartureChoice <= 4:
                DepartureName = Phases[DepartureChoice - 1]
                valid_departure = True  # post condition 
            else:
                print("Invalid choice. Please enter a number from 1 to 4.")
        else:
            print("Invalid input. Please enter a number from 1 to 4.")
    
    if DepartureChoice == 1:
        DepartureChoice2 = input("""Which part of the Perihelion Phase would you like to depart at?
1. Dawn Of Perihelion
2. Twilight of Perihelion
                                 
What is your choice? (1-2): """)
    if DepartureChoice == 2:
        DepartureChoice2 = input("""Which part of the Solar Minimum would you like to depart at?
1. First Drift
2. Final Drift
                                 
What is your choice? (1-2): """)
    if DepartureChoice == 3:
        DepartureChoice2 = input("""Which part of the Meteor Season would you like to depart at?
1. Meteor Dawn
2. Meteor Twilight
                                 
What is your choice? (1-2): """)
    if DepartureChoice == 4:
        DepartureChoice2 = input("""Which part of the Solar Maximum Phase would you like to depart at?
1. Rising Storm
2. Fading storm
                                 
What is your choice? (1-2): """)
        
    return DepartureChoice, DepartureChoice2

def SinglePartyMemberName(TeamMembNum: int) -> str:
    name = input(f"What is the name of traveler #{TeamMembNum + 2}?: ")
    return name

def InitSupplyPurch() -> tuple[int, int, int, int, int]:
    
    FuelCellPurchase = int(input(f"""
    Before beginning your treck to the main console, you should get equipped.                   
    To start, each fuel cell is 50 credits. I'd reccomend keeping at least 3 on you to maintain the ship's power level and progress. 
    How many fuel cells would you like to buy?  """))
    bill = FuelCellPurchase * 50 #Keeping track of the bill.
    
    RationsPurchase = int(input(f"""
    It's also important that your crew stays fed. I charge 10 credits per ration, and I'd recommend 5 rations per team member.
    How many rations would you like to purchase? """))
    bill += RationsPurchase * 10

    CoreCellsPurchase = int(input("""
    Core cells are powerfull ammunition that can be used in blasters to fend of foes and hunt for ressources.
    I charge 15 credits per pack and reccomend at least 10 packs. How many packs would you like to purchase? """))
    bill += CoreCellsPurchase * 15


    SuitsPurchase = int(input("""
    At 25 credits each, your crew will need to stay warm and safe against aspects such as radiation and cold. I charge 25 credits per space suit set and recomment 2 per person.
    How many space suits would you like to purchase? """))
    bill += SuitsPurchase * 25
    
    return bill, FuelCellPurchase, RationsPurchase, CoreCellsPurchase, SuitsPurchase

def DistanceRemain(distance: int) -> tuple[int, bool]:
    distance -= 1
    if distance <= 0:
        return 0, False   
    return distance, True

def PauseMenu(
    fuel_cells: int,
    rations: int,
    core_cells: int,
    suits: int,
    credits: int
) -> tuple[bool, int, int, int, int, int]:
    """
    Pause menu that can also run the minigame and apply rewards.
    Returns:
        (keep_playing, fuel_cells, rations, core_cells, suits, credits)
    """
    while True:
        print("\n=== PAUSE MENU ===")
        print("1. Quit the game")
        print("2. Resume journey")
        print("3. Play mini-game (systems trial)")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            print("Ending game. Goodbye, captain.")
            ShowAttribution()
            return False, fuel_cells, rations, core_cells, suits, credits

        elif choice == "2":
            print("Resuming your journey...")
            return True, fuel_cells, rations, core_cells, suits, credits

        elif choice == "3":
            fuel_cells, rations, core_cells, suits, credits = resolve_ion_storm_event(
                fuel_cells,
                rations,
                core_cells,
                suits,
                credits
            )
            # after minigame, loop shows pause menu again

        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

def ScreenRender(
    distance: int,
    player_x: int,
    player_y: int,
    player_img: any,
    landmark: str,
    eventpick: str,
    description: str = ""
) -> bool: 
    if window.did_user_press_key():
        return False


    window.fill_surface(12, 12, 18)                                # background color
    window.draw_rect((8, 8, 624, 464), (40, 40, 60), 1)            # border box
    window.draw_line((0, 360), (640, 360), (60, 60, 90), 1)        # horizon line

        # making little stars
    if randint(1, 6) == 6:
            sx, sy = randint(16, 624), randint(48, 448)
            window.draw_rect((sx, sy, 3, 3), (220, 220, 220), 0)

    window.blit_image(player_y, player_x, player_img)  
    window.draw_text((255, 255, 255), f"Distance: {distance}", 45)
    window.draw_text((255, 255, 255), f"Current Location: {landmark}", 10,)
    window.draw_text((255, 255, 255), eventpick, 375)

    # Draw description text if provided
    if description != "":
        window.draw_text((200, 200, 200), description, 415)


    window.display_update()
    window.wait_pause(20)
    return True

def ReplaceRandName(event: str, name: str) -> str:
    index = event.find("RANDOM_NAME")
    if index == -1:
        return event
    before = event[:index]
    after = event[index + len("RANDOM_NAME"):]
    return f"{before}{name}{after}"

def FixNames(name: str) -> str:
    #Strip the junk at the ends (keep slash)
    name = name.strip("!@#$%^&*()_+=[]}{|\\:;\"'<>,.?`~ ")

    #Normalize spaces
    name = " ".join(name.split())

    #Make everything capital
    name = name.upper()

    #go through the characters and fix lowercase logic
    result = ""
    makeupper = True
    KeepCaps = False   #for special cases like AC/DC

    i = 0
    while i < len(name):
        ch = name[i]

        if ch.isalpha():
            if makeupper:
                #name just started so decide if the whole name stays all-caps
                #look ahead to the next space
                j = name.find(" ", i)
                if j == -1:
                    word_slice = name[i:]          # to end of string
                else:
                    word_slice = name[i:j]         # up to next space

                KeepCaps = ("/" in word_slice)
                result += ch                       # already uppercase
                makeupper = False

            else:
                if KeepCaps:
                    result += ch                   # keep caps for whole word
                else:
                    #lowercase with ASCII 
                    if 'A' <= ch <= 'Z':
                        result += chr(ord(ch) + 32)
                    else:
                        result += ch

        else:
            # add punctuation/space as-is
            result += ch
            if ch == " ":
                makeupper = True
                KeepCaps = False    # reset at word boundary
            elif ch == "-":
                makeupper = True                   # new sub-word in same word
                # KeepCaps unchanged
            else:
                # other punctuation does not start a new word
                makeupper = False

        i += 1

    return result

def GetNeighbours(vertex_index: int) -> list[int]:
    neighbors = []
    row = MapMatrix[vertex_index]
    for i, value in enumerate(row):
        if value == 1:
            neighbors.append(i)
    return neighbors

def LoadLandmarkDescriptions(filename: str) -> dict[str, str]:
    descriptions: dict[str, str] = {}
    
    with open(filename, "r", encoding="utf-8") as f:
        content = f.read().strip()

    entries = content.split("\n\n")  # split by blank lines

    for entry in entries:
        if "::" in entry:
            name, desc = entry.split("::", 1)
            descriptions[name.strip()] = desc.strip()

    return descriptions

def LoadQuizQuestions(filename: str) -> list[Question]:
    questions: list[Question] = []

    try:
        with open(filename, "r", encoding="utf-8") as f:
            content = f.read().strip()
    except FileNotFoundError:
        print(f"Warning: could not open {filename}; falling back to built-in questions.")
        return build_question_bank()  # fallback on your existing questions

    blocks = content.split("\n\n")

    for block in blocks:
        lines = [line.strip() for line in block.splitlines() if line.strip() != ""]
        if not lines:
            continue

        prompt = lines[0]
        choices: list[str] = []
        correct = "A"

        for line in lines[1:]:
            lower = line.lower()
            if lower.startswith("answer:"):
                correct = line.split(":", 1)[1].strip().upper()
            else:
                choices.append(line)

        if choices and correct:
            questions.append({
                "prompt": prompt,
                "choices": choices,
                "answer": correct[0]  # just use first character (A/B/C/D)
            })

    if not questions:
        print(f"Warning: no valid questions found in {filename}; using built-in bank.")
        return build_question_bank()

    return questions

def build_question_bank() -> list[Question]:
    """
    Returns a list of question dictionaries.
    Each question has: 'prompt', 'choices', 'answer'.
    """
    questions: list[Question] = []

    questions.append({
        "prompt": "Your nav computer flags a micro-meteor swarm ahead of the ship.",
        "choices": [
            "A) Plow straight through at full speed.",
            "B) Adjust course slightly and raise shields.",
            "C) Cut engines and drift.",
            "D) Turn around and abandon the route."
        ],
        "answer": "B"
    })

    questions.append({
        "prompt": "A nearby star erupts into a gamma-ray burst.",
        "choices": [
            "A) Angle shields toward the burst.",
            "B) Open external hatches to vent radiation.",
            "C) Power down shields.",
            "D) Ignore it."
        ],
        "answer": "A"
    })

    questions.append({
        "prompt": "Fuel reserves are low; a derelict tanker floats nearby.",
        "choices": [
            "A) Dock and siphon fuel.",
            "B) Fire to detonate remaining fuel.",
            "C) Ram the tanker.",
            "D) Ignore it."
        ],
        "answer": "A"
    })

    questions.append({
        "prompt": "A strange energy signal pulses from an uncharted moon.",
        "choices": [
            "A) Land immediately.",
            "B) Run a full orbital scan first.",
            "C) Broadcast your location repeatedly.",
            "D) Shut off sensors."
        ],
        "answer": "B"
    })

    questions.append({
        "prompt": "An ion storm disrupts your comms array.",
        "choices": [
            "A) Boost power and risk overload.",
            "B) Switch to backup systems.",
            "C) Ignore the storm.",
            "D) Turn off life support to save power."
        ],
        "answer": "B"
    })

    questions.append({
        "prompt": "A pirate frigate demands you cut engines and prepare for boarding.",
        "choices": [
            "A) Comply.",
            "B) Divert extra power and evade.",
            "C) Shut down all systems and drift.",
            "D) Vent cargo bay."
        ],
        "answer": "B"
    })

    questions.append({
        "prompt": "CO₂ levels rise in a sealed crew deck.",
        "choices": [
            "A) Disable alarms.",
            "B) Send suited repairs and reroute air.",
            "C) Open all interior doors.",
            "D) Ignore it."
        ],
        "answer": "B"
    })

    questions.append({
        "prompt": "You detect a distress signal deep inside a debris field.",
        "choices": [
            "A) Fly straight in at full speed.",
            "B) Plot a slow, safe path and send a shuttle.",
            "C) Destroy the signal.",
            "D) Jam the signal."
        ],
        "answer": "B"
    })

    questions.append({
        "prompt": "An artifact in your cargo holds emits low-frequency pulses.",
        "choices": [
            "A) Break it open.",
            "B) Move to shielded storage and scan.",
            "C) Jettison it.",
            "D) Put it on the bridge."
        ],
        "answer": "B"
    })

    questions.append({
        "prompt": "A dense asteroid field rich in ores appears off-course.",
        "choices": [
            "A) Detour briefly and deploy mining drones.",
            "B) Manually mine from the ship.",
            "C) Ignore it.",
            "D) Shoot the asteroids for practice."
        ],
        "answer": "A"
    })

    questions.append({
        "prompt": "The AI suggests a full diagnostic mid-jump.",
        "choices": [
            "A) Approve diagnostic.",
            "B) Refuse and overclock systems.",
            "C) Shut down the AI.",
            "D) Delete system logs."
        ],
        "answer": "A"
    })

    questions.append({
        "prompt": "Hull vibrations detected near cargo bay.",
        "choices": [
            "A) Dismiss it.",
            "B) Run structural scan and send maintenance.",
            "C) Speed up to shake it off.",
            "D) Turn off gravity."
        ],
        "answer": "B"
    })

    return questions

def pick_random_questions(question_bank: list[Question], num_questions: int) -> list[Question]:
    """
    Returns a list of unique random questions.
    """
    total: int = len(question_bank)

    if num_questions >= total:
        shuffled = question_bank[:]
        random.shuffle(shuffled)
        return shuffled

    indices = random.sample(range(total), num_questions)
    selected: list[Question] = []

    for i in indices:
        selected.append(question_bank[i])

    return selected

def ask_single_question(question: Question) -> bool:
    """
    Asks a single question and returns True if correct.
    """
    print("\n=== SHIP SYSTEMS CHECK ===")
    print(question["prompt"], "\n")

    for choice in question["choices"]:
        print(choice)

    print()
    user_answer: str = input("Your choice (A/B/C/D): ").strip().upper()

    if user_answer:
        user_answer = user_answer[0]
    else:
        user_answer = "?"

    correct_letter: str = str(question["answer"]).upper()

    if user_answer == correct_letter:
        print("Correct.")
        return True
    else:
        print(f"Incorrect. Correct answer: {correct_letter}")
        return False

def run_ship_decision_minigame(num_questions: int) -> int:
    """
    Runs the minigame and returns number of correct answers.
    Questions are loaded from QuizQuestions.txt, with a built-in
    fallback if the file is missing or empty.
    """
    print("\n======================================")
    print("   PROTOCOL: ECLIPSE – SYSTEMS TRIAL  ")
    print("======================================\n")

    # Load from external file
    question_bank: list[Question] = LoadQuizQuestions("QuizQuestions.txt")

    # In case LoadQuizQuestions somehow returns an empty list
    if not question_bank:
        question_bank = build_question_bank()

    questions: list[Question] = pick_random_questions(question_bank, num_questions)

    correct_count: int = 0

    for q in questions:
        if ask_single_question(q):
            correct_count += 1

    print(f"\nMinigame complete: {correct_count}/{len(questions)} correct.")
    return correct_count

def resolve_ion_storm_event(
    fuel_cells: int,
    rations: int,
    core_cells: int,
    suits: int,
    credits: int
) -> tuple[int, int, int, int, int]:
    """
    Runs the minigame and adjusts supplies based on performance.
    Returns updated (fuel_cells, rations, core_cells, suits, credits).
    """

    correct: int = run_ship_decision_minigame(3)

    print("\n=== EVENT RESULTS ===")

    if correct == 3:
        print("Flawless navigation through the ion storm.")
        fuel_cells += 2
        rations += 3
        core_cells += 5
        credits += 75

    elif correct == 2:
        print("Storm navigated with minor strain.")
        fuel_cells += 1
        rations -= 1
        credits += 20
        if rations < 0: rations = 0

    else:
        print("Severe system damage sustained during storm.")
        fuel_cells -= 2
        rations -= 3
        core_cells -= 4
        credits -= 50
        if fuel_cells < 0: fuel_cells = 0
        if rations < 0: rations = 0
        if core_cells < 0: core_cells = 0
        if credits < 0: credits = 0

    print("\nUpdated supplies:")
    print(f"Fuel Cells: {fuel_cells}")
    print(f"Rations: {rations}")
    print(f"Core Cells: {core_cells}")
    print(f"Suits: {suits}")
    print(f"Credits: {credits}")

    return fuel_cells, rations, core_cells, suits, credits

def ShowAttribution() -> None:
    """
    Displays required attribution and references when the game ends.
    """
    print("\n======================================")
    print("               REFERENCES")
    print("======================================")
    print("Generated with the help of ChatGPT, by OpenAI and accessed November 29, 2025.")
    print("Sprite Generation through https://game-icons.net/1x1/delapouite/space-shuttle.html, https://game-icons.net/1x1/lorc/afterburn.html")
    print("======================================\n")

MapMatrix = [
  [0,1,0,0,0,0,0,0,0],  # starting
  [0,0,1,1,1,0,0,0,0],  # 1
  [0,1,0,0,1,1,0,0,0],  # 2
  [0,1,0,0,1,0,0,1,0],  # 3
  [0,1,1,1,0,0,1,1,0],  # 4
  [0,0,1,0,0,0,1,0,0],  # 5
  [0,0,0,0,1,1,0,0,1],  # 6
  [0,0,0,1,1,0,0,0,1],  # 7
  [0,0,0,0,0,0,0,1,1],  # 8
]

def main() -> None:
    
    debug_mode = False #by default
    if len(sys.argv) > 1 and sys.argv[1].lower() == "debug": #check if the user ran it in debug mode
        debug_mode = True
    print("DEBUG MODE:", debug_mode)  # to show the user if they're in debug mode

    bill = 0 
    PurchasingComplete = "n"

    LandmarkDistances = [
    0,    # 0: Starting Location
    200,  # 1: Delta rift passage
    150,  # 2: Cinder's wake
    200,  # 3: Ion storm array
    300,  # 4: Asteroid mining ring
    100,  # 5: Eclipse crater station
    125,  # 6: Nebula vortex
    180,  # 7: Stargrave verge
    220   # 8: Outer rim observatory
]


    LandmarkNames = [
    "Starting Location",
    "Delta rift passage",
    "Cinder's wake",
    "Ion storm array",
    "Asteroid mining ring",
    "Eclipse crater station",
    "Nebula vortex",
    "Stargrave verge",
    "Outer rim observatory",
]
    events = [
"RANDOM_NAME's oxygen tank is leaking! They'll need emergency repairs.",            #1                  
"RANDOM_NAME was struck by floating debris while performing hull maintenance.",     #2
"RANDOM_NAME accidentally vents a crate of supplies into space.",                   #3
"RANDOM_NAME has fallen ill with space sickness.",                                  #4
"Pirate raiders scan your ship and demand tribute.",                                #5
"A solar flare fries half your ship's circuitry.",                                  #6
"Your ship's food synthesizer malfunctions, producing inedible sludge.",            #7
"Your hyperdrive coil overheats, forcing an unplanned cooldown stop.",              #8
"A burst of cosmic radiation damages your navigation sensors."]                     #9
    descriptions = LoadLandmarkDescriptions("LandmarkDescriptions.txt")

    SplashScreen()
    BorderText()
    Intro("Protocol: Eclipse")
    credits, Class, ClassChoice = ClassSelect()
    LocationChoice = StartingLocationSelect()
    DepartureChoice, DepartureChoice2 = DepartureDateSelect()

    nameconfirm = "n"

    while nameconfirm.lower() == "n":
        names = []
        leader = input("What is the name of your crew leader? ")
        leader = FixNames(leader)
        names.append(leader)
        
        for i in range(4):
            name = SinglePartyMemberName(i)
            name = FixNames(name)
            names.append(name)
        for i in names:
            print("-", i)
        nameconfirm = input("Are these the correct names? (y/n): ")


#----------------------------------------------- Starting purchases --------------------------------------------------
    while PurchasingComplete.lower() == "n":
        
        bill, FuelCellPurchase, RationsPurchase, CoreCellsPurchase, SuitsPurchase  = InitSupplyPurch()
        
        if bill > credits:
            print(f"You do not have enough credits to purchase that much. You have {credits} credits and tried to spend {bill}")
            continue
        else:
            PurchasingComplete = input(f"""
Summary of spendings:
Fuel cells: {FuelCellPurchase * 50} credits
Rations: {RationsPurchase * 10} credits
Core Cells {CoreCellsPurchase * 15} credits
Suits: {SuitsPurchase * 25} credits

Is this correct? (y/n): """)

    fuel_cells: int = FuelCellPurchase
    rations: int = RationsPurchase
    core_cells: int = CoreCellsPurchase
    suits: int = SuitsPurchase

    credits -= bill
    print(f"\nFinal bill: {bill} credits. Remaining credits: {credits}\n")


    
    # ---------------------- module game ----------------------

    window.open_surface("Protocol: Eclipse — Main Loop")
    player_img = window.open_image("wagon_sprite_for_101372372.png")
    player_x, player_y = 256, 192


    current_vertex = 0       
    target_vertex = 0           
    distance = 0                 
    eventpick = ""

    Continue: bool = True
    while Continue:

                # If we are not currently travelling, show the description and ask where to go next.
        if distance == 0:
            # Decide what name to show (special case for starting location)
            if LandmarkNames[current_vertex] == "Starting Location":
                location_name = LocationChoice
            else:
                location_name = LandmarkNames[current_vertex]

            # Look up description for this location
            description_text = descriptions.get(location_name, "")

            ScreenRender(
                0,
                player_x,
                player_y,
                player_img,
                location_name,
                "",             
                description_text 
            )

            print(f"\nYou are currently at: {location_name}")

            neighbours = GetNeighbours(current_vertex)
            if len(neighbours) == 0:
                print("There are no paths from here. Your journey ends.")
                break

            print("From here you can travel to:")
            for idx, v in enumerate(neighbours, start=1):
                print(f"  {idx}. {LandmarkNames[v]}")

            choice_index: int | None = None
            while choice_index is None:
                choice_str = input("Choose your destination (number): ")
                if choice_str.isdigit():
                    opt = int(choice_str) - 1
                    if 0 <= opt < len(neighbours):
                        choice_index = opt
                    else:
                        print("Invalid choice, try again.")
                else:
                    print("Please enter a number.")

            target_vertex = neighbours[choice_index]
            distance = LandmarkDistances[target_vertex]
            print(f"\nSetting course for {LandmarkNames[target_vertex]} "
                f"({distance} lightyears away).")

            continue

        if eventpick != "":
            input("Yikes! Press enter to continue")  # pause so player can read
            eventpick = ""

        # Only trigger random events while in transit
        if debug_mode:
            if randint(0, 10) == 6:
                event = events[randint(0, 3)]
                random_crew_member = str(names[randint(1, 4)])
                eventpick = ReplaceRandName(event, random_crew_member)
                print(eventpick)
        else:
            if randint(0, 250) == 66:
                event = events[randint(0, 8)]
                random_crew_member = str(names[randint(1, 4)])
                eventpick = ReplaceRandName(event, random_crew_member)
                print(eventpick)

        # Render the screen while travelling: show distance remaining and current landmark
        location_name = LandmarkNames[current_vertex]

        # Look up the description text for this location
        description_text = descriptions.get(location_name, "")

        render_ok: bool = ScreenRender(
            distance,
            player_x,
            player_y,
            player_img,
            LandmarkNames[current_vertex],
            eventpick,
            "" 
        )

        if not render_ok:
            # A key was pressed in the window -> open pause menu
            keep_playing, fuel_cells, rations, core_cells, suits, credits = PauseMenu(
                fuel_cells,
                rations,
                core_cells,
                suits,
                credits
            )
            if not keep_playing:
                # player chose to quit in the pause menu
                break
            # if they chose resume or finished a mini-game, just continue loop
            continue

        distance, stillrun = DistanceRemain(distance)
        if not stillrun:
            current_vertex = target_vertex
            location_name = LandmarkNames[current_vertex]

            if current_vertex == 8:  # Outer rim observatory = end of journey
                print(f"\nYou have reached the final destination: {location_name}!")
                ShowAttribution()
                break              

if __name__ == "__main__":
    main()