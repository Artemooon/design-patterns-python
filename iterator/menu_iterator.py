from abc import ABC, abstractmethod
from collections.abc import Iterator, Iterable

class MenuItem:

    def __init__(self, name: str, description: str, vegetarian: bool, price: float):
        self._name = name
        self._description = description
        self._vegetarian = vegetarian
        self._price = price

    @property
    def price(self):
        return self._price

    @property
    def name(self):
        return self._name

    @property
    def description(self):
        return self._description

    @property
    def vegetarian(self):
        return self._vegetarian


# class Iterator(ABC):
#
#     @abstractmethod
#     def next(self):
#         raise NotImplementedError
#
#     @abstractmethod
#     def has_next(self) -> bool:
#         raise NotImplementedError


class DinnerMenuIterator(Iterator):

    def __init__(self, items: list[MenuItem]):
        self._position = 0
        self._items = items

    def __next__(self) -> MenuItem:
        if self._position >= len(self._items) - 1:
            raise StopIteration
        menu_item = self._items[self._position]
        self._position += 1
        return menu_item

class DinnerMenu(Iterable):
    MAX_ITEMS = 6

    def __init__(self, items: list[MenuItem]):
        self._items = items

    def __iter__(self):
        return DinnerMenuIterator(items=self._items)



class BreakfastMenuIterator(Iterator):

    def __init__(self, items: set[MenuItem]):
        self._position = 0
        self._items = list(items)

    def __next__(self) -> MenuItem:
        if self._position >= len(self._items) - 1:
            raise StopIteration
        menu_item = self._items[self._position]
        self._position += 1
        return menu_item


class BreakfastMenu(Iterable):

    def __init__(self, items: set[MenuItem]):
        self._items = items

    def __iter__(self):
        return BreakfastMenuIterator(self._items)


class Waitress:

    def __init__(self, breakfast_menu: BreakfastMenu, dinner_menu: DinnerMenu):
        self._breakfast_menu = breakfast_menu
        self._dinner_menu = dinner_menu

    def _print_menu(self, iterator: Iterator):
        for menu_item in iterator:
            print(menu_item.name + "-" + menu_item.description + " -- " + str(menu_item.price))

    def print_menu(self):

        breakfast_iter = iter(self._breakfast_menu)
        dinner_iter = iter(self._dinner_menu)

        print("----Breakfast menu----")
        self._print_menu(breakfast_iter)
        print("----Dinner Menu------")
        self._print_menu(dinner_iter)

dinner_menu_list = [
    MenuItem("Margherita Pizza", "Classic pizza with tomato, mozzarella, and basil", True, 12.99),
    MenuItem("Grilled Salmon", "Fresh salmon with lemon herb sauce and asparagus", False, 22.50),
    MenuItem("Caesar Salad", "Crisp romaine with Caesar dressing and croutons", True, 8.75),
    MenuItem("Beef Burger", "Angus beef patty with lettuce, tomato, and fries", False, 15.25),
    MenuItem("Veggie Stir-Fry", "Mixed vegetables in soy-ginger sauce with rice", True, 11.50),
    MenuItem("Chocolate Cake", "Rich chocolate cake with ganache", True, 7.95)
]

# Set of 6 menu items
breakfast_menu_set = {
    MenuItem("Margherita Pizza", "Classic pizza with tomato, mozzarella, and basil", True, 12.99),
    MenuItem("Grilled Salmon", "Fresh salmon with lemon herb sauce and asparagus", False, 22.50),
    MenuItem("Caesar Salad", "Crisp romaine with Caesar dressing and croutons", True, 8.75),
    MenuItem("Beef Burger", "Angus beef patty with lettuce, tomato, and fries", False, 15.25),
    MenuItem("Veggie Stir-Fry", "Mixed vegetables in soy-ginger sauce with rice", True, 11.50),
    MenuItem("Chocolate Cake", "Rich chocolate cake with ganache", True, 7.95)
}


breakfast_menu = BreakfastMenu(breakfast_menu_set)
dinner_menu = DinnerMenu(dinner_menu_list)

waitress = Waitress(breakfast_menu=breakfast_menu, dinner_menu=dinner_menu)

waitress.print_menu()