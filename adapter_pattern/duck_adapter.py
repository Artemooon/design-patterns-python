from abc import abstractmethod, ABC
from random import randint

class DuckABC(ABC):

    @abstractmethod
    def fly(self):
        raise NotImplementedError

    @abstractmethod
    def quack(self):
        raise NotImplementedError


class MallardDuck(DuckABC):

    def fly(self):
        print("I am flying")

    def quack(self):
        print("I can quack")


class TurkeyABC(ABC):

    @abstractmethod
    def gobble(self):
        raise NotImplementedError

    @abstractmethod
    def fly(self):
        raise NotImplementedError


class WildTurkey(TurkeyABC):

    def gobble(self):
        print("Gobble gobble")

    def fly(self):
        print("I am flying a short distance")


class DuckAdapter(TurkeyABC):

    def __init__(self, duck: DuckABC):
        self.duck = duck

    def gobble(self):
        self.duck.quack()

    def fly(self):
        # because ducks fly much better then turkeys, we allow duck to fly once per 3 times
        if randint(0, 3) == 0:
            self.duck.fly()


def test_turkey(turkey: TurkeyABC):
    turkey.fly()
    turkey.gobble()


mallard_duck = MallardDuck()

wild_turkey = WildTurkey()

duck_adapter = DuckAdapter(mallard_duck)

mallard_duck.fly()
mallard_duck.quack()

wild_turkey.fly()

test_turkey(wild_turkey)

test_turkey(duck_adapter)