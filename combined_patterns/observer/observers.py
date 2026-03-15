from combined_patterns.observer.interfaces import Quackable, Observer


class Quackologist(Observer):
    def update(self, duck: Quackable):
        print(f"Quackologist: {duck} just quacked")
