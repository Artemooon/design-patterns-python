from __future__ import annotations

import random
from abc import ABC, abstractmethod



class GumballMachine:
    state: State

    def __init__(self, count: int, location: str):
        self.count = count
        self._location = location
        self._no_quarter_state = NoQuarterState(self)
        self._has_quarter_state = HasQuarterState(self)
        self._sold_out_state = SoldOutState(self)
        self._sold_state = SoldState(self)
        self._winner_state = WinnerState(self)

        if count > 0:
            self.state = self._no_quarter_state
        else:
            self.state = self._sold_out_state

    @property
    def location(self):
        return self._location

    @property
    def no_quarter_state(self):
        return self._no_quarter_state

    @property
    def has_quarter_state(self):
        return self._has_quarter_state

    @property
    def sold_out_state(self):
        return self._sold_out_state

    @property
    def sold_state(self):
        return self._sold_state

    @property
    def winner_state(self):
        return self._winner_state

    def set_state(self, new_state: State):
        self.state = new_state

    def insert_quarter(self):
        self.state.inject_quarter()

    def eject_quarter(self):
        self.state.eject_quarter()

    def turn_crank(self):
        self.state.turn_crank()
        if self.state == self.sold_state:
            self.state.dispense()

    def release_ball(self):
        print("A gumball coming...")
        if self.count != 0:
            self.count -= 1

    def refill(self, count: int):
        self.count += count
        print("The gumball machine was refilled")
        self.state.refill()

    @property
    def is_radom_winner(self):
        return random.randint(1, 10) == 1

    def __str__(self):
        result = []
        result.append("\nMighty Gumball, Inc.")
        result.append("Python-enabled Standing Gumball Model #2004")
        result.append(f"Inventory: {self.count} gumball{'s' if self.count != 1 else ''}")
        result.append("Machine is ",)
        if self.state == self.sold_out_state:
            result.append("sold out")
        elif self.state == self.no_quarter_state:
            result.append("waiting for quarter")
        elif self.state == self.has_quarter_state:
            result.append("waiting for turn of crank")
        elif self.state == self.sold_state:
            result.append("delivering a gumball")
        return "\n".join(result) + "\n"

class State(ABC):

    @abstractmethod
    def inject_quarter(self):
        raise NotImplementedError

    @abstractmethod
    def eject_quarter(self):
        raise NotImplementedError

    @abstractmethod
    def turn_crank(self):
        raise NotImplementedError

    @abstractmethod
    def dispense(self):
        raise NotImplementedError

    @abstractmethod
    def refill(self):
        raise NotImplementedError

    def __str__(self):
        return self.__class__.__name__

class NoQuarterState(State):

    def __init__(self, gumball_machine: GumballMachine):
        self.gumball_machine = gumball_machine

    def inject_quarter(self):
        print("You inserted a quarter")
        self.gumball_machine.set_state(self.gumball_machine.has_quarter_state)

    def eject_quarter(self):
        print("You haven't inserted a quarter")

    def turn_crank(self):
        print("You turned but there's no quarter")

    def dispense(self):
        print("You need to pay first")

    def refill(self):
        print("Can not refill in that state")

class HasQuarterState(State):

    def __init__(self, gumball_machine: GumballMachine):
        self.gumball_machine = gumball_machine

    def inject_quarter(self):
        print("You can not insert another quarter")

    def eject_quarter(self):
        self.gumball_machine.set_state(self.gumball_machine.no_quarter_state)
        print("Quarter returned")

    def turn_crank(self):
        print("You turned...")
        if self.gumball_machine.is_radom_winner and self.gumball_machine.count > 1:
            self.gumball_machine.set_state(self.gumball_machine.winner_state)
        else:
            self.gumball_machine.set_state(self.gumball_machine.sold_state)

    def dispense(self):
        print("No gumball dispensed")

    def refill(self):
        print("Can not refill in that state")


class SoldState(State):

    def __init__(self, gumball_machine: GumballMachine):
        self.gumball_machine = gumball_machine

    def inject_quarter(self):
        print("Please wait, we're already giving you a gumball")

    def eject_quarter(self):
        print("Sorry, you already turned the crank")

    def turn_crank(self):
        print("Turning twice doesn't get you another gumball!")

    def dispense(self):
        self.gumball_machine.release_ball()
        if self.gumball_machine.count > 0:
            self.gumball_machine.set_state(self.gumball_machine.no_quarter_state)
        else:
            print("Oops, out of gumballs!")
            self.gumball_machine.set_state(self.gumball_machine.sold_out_state)

    def refill(self):
        print("Can not refill in that state")

class SoldOutState(State):

    def __init__(self, gumball_machine: GumballMachine):
        self.gumball_machine = gumball_machine


    def inject_quarter(self):
        print("You can't insert a quarter, the machine is sold out")

    def eject_quarter(self):
        print("You can't eject, you haven't inserted a quarter yet")

    def turn_crank(self):
        print("You turned, but there are no gumballs")

    def dispense(self):
        print("No gumball dispensed")

    def refill(self):
        self.gumball_machine.set_state(self.gumball_machine.no_quarter_state)

class WinnerState(State):

    def __init__(self, gumball_machine: GumballMachine):
        self.gumball_machine = gumball_machine

    def inject_quarter(self):
        print("You can't insert a quarter")

    def eject_quarter(self):
        print("You can't eject, you haven't inserted a quarter yet")

    def turn_crank(self):
        print("You turned, but there are no gumballs")

    def dispense(self):
        self.gumball_machine.release_ball()
        if self.gumball_machine.count == 0:
            self.gumball_machine.set_state(self.gumball_machine.sold_out_state)
        else:
            self.gumball_machine.release_ball()
            print("You are the winner! You got two gumballs")
            if self.gumball_machine.count == 0:
                self.gumball_machine.set_state(self.gumball_machine.sold_out_state)
                print("Oops, out of gumballs!")
            else:
                self.gumball_machine.set_state(self.gumball_machine.no_quarter_state)

    def refill(self):
        print("this operation is not allowed")


if __name__ == "__main__":
    gumball_machine = GumballMachine(5)

    print(gumball_machine)

    gumball_machine.insert_quarter()
    gumball_machine.turn_crank()

    print(gumball_machine)

    gumball_machine.insert_quarter()
    gumball_machine.eject_quarter()
    gumball_machine.turn_crank()

    print(gumball_machine)

    gumball_machine.insert_quarter()
    gumball_machine.turn_crank()
    gumball_machine.insert_quarter()
    gumball_machine.turn_crank()
    gumball_machine.eject_quarter()

    print(gumball_machine)

    gumball_machine.insert_quarter()
    gumball_machine.insert_quarter()
    gumball_machine.turn_crank()
    gumball_machine.insert_quarter()
    gumball_machine.turn_crank()
    gumball_machine.insert_quarter()
    gumball_machine.turn_crank()

    print(gumball_machine)

    gumball_machine.refill(20)

    print(gumball_machine)