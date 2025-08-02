import time
import sys
import os

def print_slow(text, delay=0.02):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def splash_screen():
    lines = [
        "███████╗██╗   ██╗██╗████████╗███████╗",
        "██╔════╝██║   ██║██║╚══██╔══╝██╔════╝",
        "█████╗  ██║   ██║██║   ██║   █████╗  ",
        "██╔══╝  ██║   ██║██║   ██║   ██╔══╝  ",
        "██║     ╚██████╔╝██║   ██║   ███████╗",
        "╚═╝      ╚═════╝ ╚═╝   ╚═╝   ╚══════╝",
        "",
        " WELCOME TO THE...",
        " TEXTUAL EXCURSION SUITE™",
        " A deeply serious collection of absurd adventures.",
        ""
    ]
    for line in lines:
        print_slow(line, delay=0.01)
    time.sleep(0.5)

def show_menu():
    print_slow("\nPlease choose your diversion:")
    print("1. Burt is a Good Boy™")
    print("2. NOTHING: 'a game' ")
    print("3. Exit")

def launch_bagb():
    try:
        os.system("python bagb_game_splash.py")
    except Exception as e:
        print_slow(f"Error launching Burt: {e}")

def launch_nothing():
    try:
        os.system("python nothing_game.py")
    except Exception as e:
        print_slow(f"Error launching Nothing: {e}")


def main():
    splash_screen()
    while True:
        show_menu()
        choice = input("\n> ")
        if choice == "1":
            print_slow("\nLaunching 'Burt is a Good Boy™'...")
            launch_bagb()
        elif choice == "2":
            print_slow("\nLaunching 'Nothing'...")
            launch_nothing()
        elif choice == "3":
            print_slow("Farewell, brave typist.")
            break
        else:
            print_slow("That’s not a valid portal, friend.")

if __name__ == "__main__":
    main()
