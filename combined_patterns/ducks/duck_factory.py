from abstract_duck_factory import AbstractDuckFactory
from concrete_ducks import MallardDuck, RedheadDuck, DuckCall, RubberDuck

class DuckFactory(AbstractDuckFactory):
    def create_mallard_duck(self):
        return MallardDuck()

    def create_redhead_duck(self):
        return RedheadDuck()

    def create_duck_call(self):
        return DuckCall()

    def create_rubber_duck(self):
        return RubberDuck()
