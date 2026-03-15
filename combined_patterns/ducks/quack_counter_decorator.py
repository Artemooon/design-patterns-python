from combined_patterns.observer.interfaces import Quackable, Observer
from combined_patterns.observer.observable import Observable


class QuackCounter(Quackable):
    counter = 0

    def __init__(self, duck: Quackable):
        self.duck = duck
        self.observable = Observable(self)

    def quack(self):
        self.duck.quack()
        QuackCounter.counter += 1

    @classmethod
    def get_quacks_count(cls):
        return cls.counter

    def add_observer(self, observer: Observer):
        self.duck.add_observer(observer)

    def notify_observers(self):
        self.duck.notify_observers()