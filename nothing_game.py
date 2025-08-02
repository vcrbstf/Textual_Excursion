import time
import msvcrt  # Windows-only. For Unix, use sys.stdin + termios

def print_slow(text, delay=0.03):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def game_loop():
    print_slow("Welcome to...")
    time.sleep(0.5)
    print_slow("███╗   ██╗ ██████╗ ████████╗██╗  ██╗██╗███╗   ██╗ ██████╗")
    print_slow("████╗  ██║██╔═══██╗╚══██╔══╝██║  ██║██║████╗  ██║██╔════╝")
    print_slow("██╔██╗ ██║██║   ██║   ██║   ███████║██║██╔██╗ ██║██║     ")
    print_slow("██║╚██╗██║██║   ██║   ██║   ██╔══██║██║██║╚██╗██║██║     ")
    print_slow("██║ ╚████║╚██████╔╝   ██║   ██║  ██║██║██║ ╚████║╚██████╗")
    print_slow("╚═╝  ╚═══╝ ╚═════╝    ╚═╝   ╚═╝  ╚═╝╚═╝╚═╝  ╚═══╝ ╚═════╝")
    print()
    print_slow("The rules are simple: Do NOTHING.")
    print_slow("The moment you press a key, the game ends.")
    print()

    print("Starting... Now.")
    start_time = time.time()

    while True:
        if msvcrt.kbhit():
            break
        time.sleep(0.01)

    end_time = time.time()
    duration = end_time - start_time
    print_slow(f"Game over. You did nothing for {duration:.2f} seconds.")
    input("Press Enter to return to the void...")

if __name__ == "__main__":
    game_loop()
