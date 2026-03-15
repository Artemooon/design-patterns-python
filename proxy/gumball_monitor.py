from gumnail_machine_state import GumballMachine

class GumballMonitor:
    def __init__(self, machine: GumballMachine):
        self.machine = machine

    def report(self):
        print(f"Gumball Machine: {self.machine.location}")
        print(f"Current inventory: {self.machine.count} gumballs")
        print(f"Current state: {self.machine.state}")