from combined_patterns.observer.interfaces import Quackable, Observer


class Observable:
    def __init__(self, duck: Quackable):
        self.duck = duck
        self.observers: list[Observer] = []

    def add_observer(self, observer: Observer):
        self.observers.append(observer)

    def notify_observers(self):
        for observer in self.observers:
            # breakpoint()
            observer.update(self.duck)
