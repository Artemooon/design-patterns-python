from __future__ import annotations
from abc import ABC, abstractmethod

class Observer(ABC):
    @abstractmethod
    def update(self, duck: Quackable): pass

class Quackable(ABC):
    @abstractmethod
    def quack(self): pass

    @abstractmethod
    def add_observer(self, observer: Observer): pass

    @abstractmethod
    def notify_observers(self): pass

    def __str__(self):
        return self.__class__.__name__
