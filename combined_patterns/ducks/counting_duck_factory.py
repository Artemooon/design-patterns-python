from combined_patterns.ducks.abstract_duck_factory import AbstractDuckFactory
from combined_patterns.ducks.concrete_ducks import MallardDuck, RedheadDuck, RubberDuck, DuckCall
from combined_patterns.ducks.quack_counter_decorator import QuackCounter
from combined_patterns.observer.interfaces import Quackable


class CountingDuckFactory(AbstractDuckFactory):
    def create_mallard_duck(self) -> Quackable:
        return QuackCounter(MallardDuck())

    def create_redhead_duck(self) -> Quackable:
        return QuackCounter(RedheadDuck())

    def create_rubber_duck(self) -> Quackable:
        return QuackCounter(RubberDuck())

    def create_duck_call(self) -> Quackable:
        return QuackCounter(DuckCall())