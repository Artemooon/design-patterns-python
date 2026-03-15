from abc import ABC, abstractmethod

from combined_patterns.observer.interfaces import Quackable


class AbstractDuckFactory(ABC):
    @abstractmethod
    def create_mallard_duck(self) -> Quackable: pass

    @abstractmethod
    def create_redhead_duck(self) -> Quackable: pass

    @abstractmethod
    def create_duck_call(self) -> Quackable: pass

    @abstractmethod
    def create_rubber_duck(self) -> Quackable: pass
