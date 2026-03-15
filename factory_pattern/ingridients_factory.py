from abc import ABC, abstractmethod


# Ingredients classes

class Dough(ABC):
    pass

class Sauce(ABC):
    pass


class Cheese(ABC):
    pass

class Veggie(ABC):
    pass


# This is abstract factory pattern
class PizzaIngredientFactory(ABC):

    @abstractmethod
    def create_dough(self) -> Dough:
        raise NotImplementedError

    @abstractmethod
    def create_sauce(self) -> Sauce:
        raise NotImplementedError

    @abstractmethod
    def create_cheese(self) -> Cheese:
        raise NotImplementedError

    @abstractmethod
    def create_veggies(self) -> list[Veggie]:
        raise NotImplementedError

class ThinCrustDough(Dough):
    pass

class MarinaraSauce(Sauce):
    pass

class ReggianoCheese(Cheese):
    pass

class Garlic(Veggie):
    pass

class Onion(Veggie):
    pass

class ThickCrustDough(Dough):
    pass

class PlumTomatoSauce(Sauce):
    pass

class MozzarellaCheese(Cheese):
    pass

class Spinach(Veggie):
    pass

class BlackOlives(Veggie):
    pass

class NyPizzaIngredientFactory(PizzaIngredientFactory):

    def create_dough(self) -> Dough:
        return ThinCrustDough()

    def create_sauce(self) -> Sauce:
        return MarinaraSauce()

    def create_cheese(self) -> Cheese:
        return ReggianoCheese()

    def create_veggies(self) -> list[Veggie]:
        return [Onion(), Garlic()]


class ChicagoPizzaIngredientFactory(PizzaIngredientFactory):

    def create_dough(self) -> Dough:
        return ThickCrustDough()

    def create_sauce(self) -> Sauce:
        return PlumTomatoSauce()

    def create_cheese(self) -> Cheese:
        return MozzarellaCheese()

    def create_veggies(self) -> list[Veggie]:
        return [BlackOlives(), Spinach()]

