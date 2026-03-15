from abc import abstractmethod, ABC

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


class TurkeyAdapter(DuckABC):

    def __init__(self, turkey: TurkeyABC):
        self.turkey = turkey

    def quack(self):
        self.turkey.gobble()

    def fly(self):
        for i in range(5):
            self.turkey.fly()


def test_duck(duck: DuckABC):
    duck.fly()
    duck.quack()


mallard_duck = MallardDuck()

wild_turkey = WildTurkey()

turkey_adapter = TurkeyAdapter(wild_turkey)

mallard_duck.fly()
mallard_duck.quack()

wild_turkey.fly()

test_duck(mallard_duck)

test_duck(turkey_adapter)