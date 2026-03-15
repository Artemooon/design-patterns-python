from abc import abstractmethod, ABC
from typing import final

class CaffeineBeverage(ABC):

    @final
    # THIS IS A TEMPLATE METHOD
    def prepare_recipe(self):
        self.boil_water()
        self.brew()
        self.pour_in_cup()
        self.add_condiments()

    def boil_water(self):
        print("Boiling water")

    def pour_in_cup(self):
        print("Pouring into cup")

    @abstractmethod
    def brew(self):
        raise NotImplementedError

    @abstractmethod
    def add_condiments(self):
        raise NotImplementedError


class Tea(CaffeineBeverage):

    def brew(self):
        print("Stepping the tea")

    def add_condiments(self):
        print("Adding lemon slice to the tea")


class Coffe(CaffeineBeverage):

    def brew(self):
        print("Dripping coffe through filter")

    def add_condiments(self):
        print("Add sugar and milk")



tea = Tea()
coffe = Coffe()

tea.prepare_recipe()
coffe.prepare_recipe()