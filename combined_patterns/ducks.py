from __future__ import annotations
from abc import abstractmethod, ABC


class Quackable(ABC):

    @abstractmethod
    def quack(self):
        raise NotImplementedError

    @abstractmethod
    def add_observer(self, observer: Observer):
        raise NotImplementedError

    @abstractmethod
    def notify_observers(self):
        raise NotImplementedError

    def __str__(self):
        return self.__class__.__name__

class Observer(ABC):

    @abstractmethod
    def update(self, duck: Quackable):
        raise NotImplementedError

class Observable(Quackable):

    def __init__(self, duck: Quackable):
        self.duck = duck
        self.observers: list[Observer] = []

    def add_observer(self, observer: Observer):
        self.observers.append(observer)

    def notify_observers(self):
        for observer in self.observers:
            observer.update(self.duck)

class AbstractDuckFactory(ABC):

    @abstractmethod
    def create_mallard_duck(self) -> Quackable:
        raise NotImplementedError

    @abstractmethod
    def create_redhead_duck(self) -> Quackable:
        raise NotImplementedError

    @abstractmethod
    def create_duck_call(self) -> Quackable:
        raise NotImplementedError

    @abstractmethod
    def create_rubber_duck(self) -> Quackable:
        raise NotImplementedError


class DuckFactory(AbstractDuckFactory):


    def create_mallard_duck(self) -> Quackable:
        return MallardDuck()

    def create_redhead_duck(self) -> Quackable:
        return RedheadDuck()

    def create_rubber_duck(self) -> Quackable:
        return RubberDuck()

    def create_duck_call(self) -> Quackable:
        return DuckCall()


class CountingDuckFactory(AbstractDuckFactory):
    def create_mallard_duck(self) -> Quackable:
        return QuackCounter(MallardDuck())

    def create_redhead_duck(self) -> Quackable:
        return QuackCounter(RedheadDuck())

    def create_rubber_duck(self) -> Quackable:
        return QuackCounter(RubberDuck())

    def create_duck_call(self) -> Quackable:
        return QuackCounter(DuckCall())


class GooseABC(ABC):

    @abstractmethod
    def honk(self):
        raise NotImplementedError

class GooseToDuckAdapter(Quackable):

    def __init__(self, goose: GooseABC):
        self.goose = goose

    def quack(self):
        self.goose.honk()

class QuackCounter(Quackable):
    counter = 0

    def __init__(self, duck: Quackable):
        self.duck = duck

    def quack(self):
        self.duck.quack()
        QuackCounter.counter += 1

    @classmethod
    def get_quacks_count(cls):
        return cls.counter

class MallardDuck(Quackable):

    def __init__(self):
        self.observable = Observable(self)

    def quack(self):
        print("Quack")
        self.notify_observers()

    def add_observer(self, observer: Observer):
        self.observable.add_observer(observer)

    def notify_observers(self):
        self.observable.notify_observers()

class RedheadDuck(Quackable):

    def quack(self):
        print("Quack")


class DuckCall(Quackable):

    def quack(self):
        print("Kwak")


class RubberDuck(Quackable):

    def quack(self):
        print("Squeak")


class Goose(GooseABC):

    def honk(self):
        print("Honk")

class Flock(Quackable):

    def __init__(self):
        self.quackers: list[Quackable] = []

    def add(self, quacker: Quackable):
        self.quackers.append(quacker)

    def quack(self):
        quackers_iterator = iter(self.quackers)

        for quacker in quackers_iterator:
            quacker.quack()

class Quackologist(Observer):

    def update(self, duck: QuackableObservable):
        print(f"Quackologist: {duck} just quacked")

class DuckSimulator:

    def simulate(self, duck_factory: AbstractDuckFactory):

        mallard_duck = duck_factory.create_mallard_duck()
        red_head_duck = duck_factory.create_redhead_duck()
        duck_call = duck_factory.create_duck_call()
        rubber_duck = duck_factory.create_rubber_duck()
        goose_duck = Goose()

        print("Duck Simulator: With composite - Flocks")

        flock_of_ducks = Flock()

        flock_of_ducks.add(mallard_duck)
        flock_of_ducks.add(red_head_duck)
        flock_of_ducks.add(duck_call)
        flock_of_ducks.add(rubber_duck)

        flock_of_mallards = Flock()

        flock_of_mallards.add(mallard_duck)
        flock_of_mallards.add(mallard_duck)
        flock_of_mallards.add(mallard_duck)
        flock_of_mallards.add(mallard_duck)

        flock_of_ducks.add(flock_of_mallards)

        print("Duck Simulator: Whole Flock Simulator")

        self._simulate(flock_of_ducks)

        print("Duck Simulator: Mallards Flock Simulator")

        self._simulate(flock_of_mallards)

        print(f"The ducks quacked: {QuackCounter.get_quacks_count()} times")

    def _simulate(self, duck: Quackable):
        duck.quack()


duck_simulator = DuckSimulator()
duck_factory = CountingDuckFactory()

duck_simulator.simulate(duck_factory)