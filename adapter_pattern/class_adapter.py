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


class DuckAdapter(WildTurkey, MallardDuck):

    def gobble(self):
        super(MallardDuck, self).quack()

    def fly(self):
        super(MallardDuck, self).fly()

def test_turkey(turkey: WildTurkey):
    turkey.fly()
    turkey.gobble()


mallard_duck = MallardDuck()

wild_turkey = WildTurkey()

duck_adapter = DuckAdapter()

mallard_duck.fly()
mallard_duck.quack()

wild_turkey.fly()

test_turkey(wild_turkey)

test_turkey(duck_adapter)