from enum import Enum
from abc import ABC, abstractmethod

from factory_pattern.ingridients_factory import Dough, Sauce, Veggie, Cheese, PizzaIngredientFactory, \
    NyPizzaIngredientFactory, ChicagoPizzaIngredientFactory


class PizzaTypesEnum(str, Enum):
    FROMADGO = "fromadgo"
    PEPERONI = "peperoni"
    NY_PIZZA = "ny_pizza"
    CHICAGO_PIZZA = "chicago_pizza"

class Pizza(ABC):
    toppings = []

    dough: Dough
    sauce: Sauce
    veggies: list[Veggie]
    cheese: Cheese

    @abstractmethod
    def prepare(self):
        raise NotImplementedError

    @property
    @abstractmethod
    def name(self):
        raise NotImplementedError

    @property
    @abstractmethod
    def sauce(self):
        raise NotImplementedError

    @sauce.setter
    def sauce(self, value: Sauce):
        raise NotImplementedError

    @abstractmethod
    def deliver(self):
        raise NotImplementedError

    @abstractmethod
    def bake(self):
        raise NotImplementedError

    def box(self):
        print("Place pizza in the pizza box")

class CheesePizza(Pizza):

    def __init__(self, ingredient_factory: PizzaIngredientFactory):
        self.ingredient_factory = ingredient_factory

    def prepare(self):
        print(f"Preparing: {self.name}")
        dough = self.ingredient_factory.create_dough()
        sauce = self.ingredient_factory.create_sauce()
        cheese = self.ingredient_factory.create_cheese()

class FromadgoPizza(Pizza):

    def __init__(self, ingredient_factory: PizzaIngredientFactory):
        self.ingredient_factory = ingredient_factory

    def prepare(self):
        print(f"Preparing: {self.name}")
        dough = self.ingredient_factory.create_dough()
        sauce = self.ingredient_factory.create_sauce()
        cheese = self.ingredient_factory.create_cheese()

    def deliver(self):
        print("Fromadgo pizza delivered")

    def bake(self):
        print("Fromadgo baked")

    def name(self):
        return "FromadgoPizza"


class PeperoniPizza(Pizza):

    def deliver(self):
        print("Peperonni pizaa delivered")


    def bake(self):
        print("PeperoniPizza baked")

    def name(self):
        return "Peperonni pizaa"

class SaloPizza(Pizza):

    def deliver(self):
        print("Peperonni pizaa delivered")


    def bake(self):
        print("PeperoniPizza baked")

    def name(self):
        return "Salo pizaa"

    def sauce(self):
        return self.sauce

class NyStylePizza(Pizza):

    def __init__(self, ingredient_factory: PizzaIngredientFactory):
        self.ingredient_factory = ingredient_factory

    def prepare(self):
        print(f"Preparing: {self.name}")
        self.dough = self.ingredient_factory.create_dough()
        self.sauce = self.ingredient_factory.create_sauce()
        self.cheese = self.ingredient_factory.create_cheese()
        self.veggies = self.ingredient_factory.create_veggies()

    @property
    def name(self):
        return "Ny Style pizza"

    @property
    def sauce(self):
        return "Marinara sauce"

    def deliver(self):
        print("NY pizaa delivered")


    def bake(self):
        print("NY pizza baked")


class ChicagoPizza(Pizza):

    def __init__(self, ingredient_factory: PizzaIngredientFactory):
        self.ingredient_factory = ingredient_factory

    @property
    def name(self):
        return "Chicago pizza"

    @property
    def sauce(self):
        return "Tomato sauce"

    def deliver(self):
        print("Chicago pizaa delivered")


    def bake(self):
        print("Chicago pizza baked")

    def prepare(self):
        dough = self.ingredient_factory.create_dough()
        sauce = self.ingredient_factory.create_sauce()
        cheese = self.ingredient_factory.create_cheese()
        veggies = self.ingredient_factory.create_veggies()

# This is regular factory
# class PizzaFactoryABC(ABC):
#
#     @abstractmethod
#     def create(self) -> Pizza:
#         raise NotImplementedError


# class PizzaFactory:
#
#     def create(self, pizza_type: PizzaTypesEnum):
#
#         if pizza_type == "fromadgo":
#             return FromadgoPizza()
#         elif pizza_type == "peperoni":
#             return PeperoniPizza()
#         else:
#             return None


# This is factory method pattern
class PizzaStore(ABC):
    def orderPizza(self, pizzaType: PizzaTypesEnum):

        pizza: Pizza = self.createPizza(pizzaType)
        pizza.bake()
        pizza.deliver()

        return pizza

    @abstractmethod
    def createPizza(self, pizzaType: PizzaTypesEnum) -> Pizza:
        raise NotImplementedError

class NYStylePizzaStore(PizzaStore):

    def createPizza(self, pizzaType: PizzaTypesEnum) -> Pizza:
        pizza_ingredient_factory = NyPizzaIngredientFactory()

        if pizzaType  == PizzaTypesEnum.FROMADGO:
            return FromadgoPizza(pizza_ingredient_factory)
        elif pizzaType == PizzaTypesEnum.NY_PIZZA:
            return NyStylePizza(pizza_ingredient_factory)
        else:
            raise AttributeError("We do not have this Pizza type, sorry")

class ChicagoStylePizzaStore(PizzaStore):

    def createPizza(self, pizzaType: PizzaTypesEnum) -> Pizza:
        pizza_ingredient_factory = ChicagoPizzaIngredientFactory()

        if pizzaType  == PizzaTypesEnum.CHICAGO_PIZZA:
            return ChicagoPizza(pizza_ingredient_factory)
        elif pizzaType == PizzaTypesEnum.PEPERONI:
            return PeperoniPizza()
        else:
            raise AttributeError("We do not have this Pizza type, sorry")

# pizza_factory = PizzaFactory()
#
# fromadgo = pizza_factory.create("fromadgo")
#
# fromadgo.order()

# pizza_store = PizzaStore(pizza_factory)
#
# pizza_store.orderPizza("fromadgo")

ny_pizza_store = NYStylePizzaStore()
chicago_pizza_store = ChicagoStylePizzaStore()


ny_pizza = ny_pizza_store.orderPizza(PizzaTypesEnum.NY_PIZZA)

print(f"{ny_pizza.name} order completed")


chicago_pizza = chicago_pizza_store.orderPizza(PizzaTypesEnum.CHICAGO_PIZZA)

print(f"{chicago_pizza.name} order completed")

class UkrainePizzaStore(PizzaStore):

    def createPizza(self, pizzaType: PizzaTypesEnum) -> Pizza:
        if pizzaType == PizzaTypesEnum.PEPERONI:
            return SaloPizza()
        else:
            raise AttributeError("We do not have this Pizza type, sorry")

