from combined_patterns.observer.interfaces import Quackable, Observer
from combined_patterns.observer.observable import Observable


class Flock(Quackable):
    def __init__(self):
        self.quackers: list[Quackable] = []
        self.observable = Observable(self)

    def add(self, quacker: Quackable):
        self.quackers.append(quacker)

    def quack(self):
        for duck in self.quackers:
            duck.quack()

    def add_observer(self, observer: Observer):
        for duck in self.quackers:
            duck.add_observer(observer)

    def notify_observers(self):
        pass