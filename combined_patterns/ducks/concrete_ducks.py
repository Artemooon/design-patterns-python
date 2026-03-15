from combined_patterns.observer.observable import Observable
from combined_patterns.observer.interfaces import Observer, Quackable

class MallardDuck(Quackable):
    def __init__(self):
        self.observable = Observable(self)

    def quack(self):
        print("Quack")
        self.observable.notify_observers()

    def add_observer(self, observer: Observer):
        self.observable.add_observer(observer)

    def notify_observers(self):
        self.observable.notify_observers()

class RedheadDuck(Quackable):
    def __init__(self):
        self.observable = Observable(self)

    def quack(self):
        print("Quack")
        self.observable.notify_observers()

    def add_observer(self, observer: Observer):
        self.observable.add_observer(observer)

    def notify_observers(self):
        self.observable.notify_observers()

class DuckCall(Quackable):
    def __init__(self):
        self.observable = Observable(self)

    def quack(self):
        print("Kwak")
        self.observable.notify_observers()

    def add_observer(self, observer: Observer):
        self.observable.add_observer(observer)

    def notify_observers(self):
        self.observable.notify_observers()

class RubberDuck(Quackable):
    def __init__(self):
        self.observable = Observable(self)

    def quack(self):
        print("Squeak")
        self.observable.notify_observers()

    def add_observer(self, observer: Observer):
        self.observable.add_observer(observer)

    def notify_observers(self):
        self.observable.notify_observers()