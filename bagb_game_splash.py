import time
import sys
import random

burt_status = 0
day = 1

def print_slow(text, delay=0.03):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def pause():
    input("\n(Press Enter to continue...)\n")

def splash_screen():
    art = [
        " ____   ___    ____   ____   ",
        "| __ ) / _ \\  | __ ) | __ )  ",
        "|  _ \\| | | | |  _ \\ |  _ \\ ",
        "| |_) | |_| | | |_) || |_) | ",
        "|____/ \\___/  |____/ |____/  ",
        "                             ",
        "Burt is a Good Boy™",
    ]
    for line in art:
        print_slow(line, delay=0.01)
    pause()

def start_of_day():
    global burt_status
    burt_status = random.randint(-2, 2)
    mood_messages = [
        "Burt woke up with a bounce in his step.",
        "Burt seems unusually calm this morning.",
        "Burt is giving you side-eye... something's up.",
        "Burt howled once and went back to bed. Classic.",
        "Burt appears to be dreaming while awake.",
        "Burt has a wild look in his eye today.",
        "You sense this will be... a strange day."
    ]
    print_slow(f"Day {day} begins...\n")

    print_slow(random.choice(mood_messages))
    pause()

def choose_actions(action_pool):
    good = random.choice(action_pool['good'])
    neutral = random.choice(action_pool['neutral'])
    bad = random.choice(action_pool['bad'])
    actions = [(good, 1), (neutral, 0), (bad, -1)]
    random.shuffle(actions)
    return actions

def handle_time_of_day(label, action_pool):
    global burt_status
    print_slow(f"{label}: What will Burt do?")
    actions = choose_actions(action_pool)
    for i, (text, _) in enumerate(actions, 1):
        print(f"{i}. {text}")
    choice = input("> ")
    try:
        index = int(choice) - 1
        effect = actions[index][1]
        burt_status += effect
        result_text = {
            1: "Burt seems pleased.",
            0: "Burt wags his tail.",
            -1: "Burt looks guilty."
        }[effect]
        print_slow(result_text)
    except (ValueError, IndexError):
        print_slow("Burt does a confused spin.")
    pause()

def handle_morning():
    morning_pool = {
        "good": ["Jump on the bed and cuddle", "Fetch the newspaper", "Wait by the door patiently"],
        "neutral": ["Sniff around the kitchen", "Roll in the laundry", "Wander aimlessly"],
        "bad": ["Chew the couch", "Bark at nothing", "Knock over the trash can"]
    }
    handle_time_of_day("Morning", morning_pool)

def handle_afternoon():
    afternoon_pool = {
        "good": ["Play fetch", "Help with garden work", "Guard the yard"],
        "neutral": ["Nap in the sun", "Watch birds", "Lick the window"],
        "bad": ["Dig in the flower bed", "Eat a bug", "Chase a cat"]
    }
    handle_time_of_day("Afternoon", afternoon_pool)

def handle_night():
    night_pool = {
        "good": ["Wait calmly for dinner", "Lay quietly by the fire", "Bring slippers"],
        "neutral": ["Stare into the void", "Wander the halls", "Sniff around the door"],
        "bad": ["Steal food from the table", "Knock over the water bowl", "Chew a shoe"]
    }
    handle_time_of_day("Night", night_pool)

def handle_late_night():
    global burt_status
    print_slow("Late Night: Dreams...")
    if burt_status >= 3:
        print_slow("Burt dreams of flying through sausage clouds.")
    elif burt_status <= -2:
        print_slow("Burt dreams of being chased by floating shoes.")
    else:
        print_slow("Burt dreams of an endless walk. Peaceful.")
    pause()

def end_of_day_summary():
    global burt_status
    print_slow(f"Day over. Burt's current Good Boy score: {burt_status}")
    if burt_status >= 3:
        print_slow("Burt is a LEGENDARY GOOD BOY.")
    elif burt_status >= 1:
        print_slow("Burt is a pretty good boy.")
    elif burt_status == 0:
        print_slow("Burt is... okay.")
    else:
        print_slow("Burt is a bit of a rascal today.")

def main_game_loop():
    global day
    splash_screen()
    print_slow("Welcome to BAGB: Burt is a Good Boy!\n")
    while True:
        start_of_day()
        handle_morning()
        handle_afternoon()
        handle_night()
        handle_late_night()
        end_of_day_summary()
        again = input("\nPlay another day? (y/n): ")
        if again.lower() != 'y':
            print_slow("Thanks for playing!")
            break
        day += 1

if __name__ == "__main__":
    main_game_loop()
