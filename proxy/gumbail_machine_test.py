import sys

from gumnail_machine_state import GumballMachine
from gumball_monitor import GumballMonitor


def main():
    if len(sys.argv) < 3:
        print("Usage: python gumball_test_drive.py <name> <inventory>")
        sys.exit(1)

    try:
        count = int(sys.argv[2])
    except ValueError as e:
        print(e)
        sys.exit(1)

    gumball_machine = GumballMachine(count=count, location=sys.argv[1])
    monitor = GumballMonitor(gumball_machine)

    print(gumball_machine)

    gumball_machine.insert_quarter()
    gumball_machine.turn_crank()
    gumball_machine.insert_quarter()
    gumball_machine.turn_crank()

    print(gumball_machine)

    gumball_machine.insert_quarter()
    gumball_machine.turn_crank()
    gumball_machine.insert_quarter()
    gumball_machine.turn_crank()

    print(gumball_machine)

    gumball_machine.insert_quarter()
    gumball_machine.turn_crank()
    gumball_machine.insert_quarter()
    gumball_machine.turn_crank()

    print(gumball_machine)

    gumball_machine.insert_quarter()
    gumball_machine.turn_crank()
    gumball_machine.insert_quarter()
    gumball_machine.turn_crank()

    print(gumball_machine)

    gumball_machine.insert_quarter()
    gumball_machine.turn_crank()
    gumball_machine.insert_quarter()
    gumball_machine.turn_crank()

    print(gumball_machine)

    monitor.report()

if __name__ == "__main__":
    main()
