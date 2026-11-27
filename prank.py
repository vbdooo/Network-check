import os
import random
import sys
import time

# Enables colors in Windows terminal
os.system("")

RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RESET = "\033[0m"
BOLD = "\033[1m"


def type_out(text, color=GREEN, delay=0.03):
    sys.stdout.write(color)
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay)
    sys.stdout.write(RESET + "\n")


def progress(label, color=GREEN, seconds=3):
    steps = 30
    for i in range(steps + 1):
        bar = "#" * i + "-" * (steps - i)
        pct = int(i / steps * 100)
        sys.stdout.write(f"\r{color}{label} [{bar}] {pct}%{RESET}")
        sys.stdout.flush()
        time.sleep(seconds / steps)
    print()


def fake_ip():
    return ".".join(str(random.randint(11, 250)) for _ in range(4))


def matrix_rain(lines=25):
    chars = "01ABCDEF#$%&@"
    for _ in range(lines):
        print(GREEN + "".join(random.choice(chars) for _ in range(random.randint(40, 90))) + RESET)
        time.sleep(0.07)


def i_know_you(name, city):
    import getpass
    import platform
    from datetime import datetime

    os.system("cls" if os.name == "nt" else "clear")
    type_out("Identifying target...", YELLOW, 0.05)
    time.sleep(1)
    progress("Matching identity        ", RED, 3)
    print()
    type_out(f"NAME ........ {name.upper()}", RED, 0.06)
    time.sleep(0.8)
    type_out(f"USER ........ {getpass.getuser()}", RED, 0.06)
    time.sleep(0.8)
    type_out(f"DEVICE ...... {platform.node()}", RED, 0.06)
    time.sleep(0.8)
    if city:
        type_out(f"LOCATION .... {city.upper()}", RED, 0.06)
        time.sleep(0.8)
    type_out(f"TIME ........ {datetime.now().strftime('%H:%M:%S')}", RED, 0.06)
    time.sleep(1.5)
    print()
    type_out(f"I KNOW WHO YOU ARE, {name.upper()}.", RED + BOLD, 0.1)
    time.sleep(1)
    type_out("I KNOW WHERE YOU ARE.", RED + BOLD, 0.1)
    time.sleep(1)
    type_out("I AM WATCHING YOU RIGHT NOW...", RED + BOLD, 0.12)
    time.sleep(2.5)


def main():
    # Type these before handing the laptop to your friend
    name = input("Friend's name: ").strip() or "Friend"
    city = input("Friend's city (optional): ").strip()
    os.system("cls" if os.name == "nt" else "clear")
    print(RED + BOLD + "!!! WARNING: UNAUTHORIZED ACCESS DETECTED !!!" + RESET)
    time.sleep(1.5)

    type_out("Initializing remote connection...", GREEN)
    type_out(f"Target locked: {fake_ip()}", YELLOW)
    progress("Scanning open ports      ", GREEN, 3)
    type_out("Port 22 ........ OPEN", GREEN, 0.02)
    type_out("Port 443 ....... OPEN", GREEN, 0.02)
    type_out("Port 3389 ...... VULNERABLE", RED, 0.02)

    time.sleep(1)
    progress("Bypassing firewall       ", YELLOW, 3)
    type_out("Firewall bypassed. Root access GRANTED.", RED, 0.04)

    time.sleep(1)
    matrix_rain()

    progress("Accessing webcam         ", RED, 3)
    progress("Copying photos           ", RED, 4)
    progress("Reading messages         ", RED, 3)
    progress("Uploading to dark server ", RED, 4)

    time.sleep(1)
    i_know_you(name, city)
    os.system("cls" if os.name == "nt" else "clear")
    for _ in range(6):
        print(RED + BOLD + "   YOUR DEVICE HAS BEEN HACKED   " + RESET)
        time.sleep(0.4)
        os.system("cls" if os.name == "nt" else "clear")
        time.sleep(0.2)

    type_out("Deleting everything in 5...", RED, 0.08)
    for n in range(4, 0, -1):
        time.sleep(1)
        type_out(f"{n}...", RED, 0.05)
    time.sleep(1)

    os.system("cls" if os.name == "nt" else "clear")
    print(GREEN + BOLD)
    print("  ========================================")
    print("   ###### :D")
    print("   see you ")
    print("  ========================================" + RESET)
    input("\nPress Enter to close...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(RESET + "\nStopped.")