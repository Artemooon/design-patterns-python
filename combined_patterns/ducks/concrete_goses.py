from combined_patterns.observer.interfaces import Quackable


class Goose:
    def honk(self):
        print("Honk")

class GooseToDuckAdapter(Quackable):
    def __init__(self, goose: Goose):
        self.goose = goose

    def quack(self):
        self.goose.honk()

    def add_observer(self, observer):
        pass

    def notify_observers(self):
        pass