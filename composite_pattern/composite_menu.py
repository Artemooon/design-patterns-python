from abc import ABC, abstractmethod
from collections.abc import Iterator


class CompositeIterator(Iterator):

    def __init__(self, iterator: Iterator):
        self._stack = []
        self._stack.append(iterator)

    def __next__(self):
        if self.has_next():
            iterator = self._stack[-1]
            if iterator:
                component = next(iterator)
                print("component", component)
                self._stack.append(component.create_iterator())
                return component
            return None
        return None

    def has_next(self):
        if len(self._stack) == 0:
            return False
        else:
            iterator = self._stack[-1]
            try:
                next(iterator)
                return True
            except StopIteration:
                self._stack.pop()
                return self.has_next()
            # if not iterator.has_next():
            #     self._stack.pop()
            #     return self.has_next()
            # else:
            #     return True

class NullIterator(Iterator):

    def __next__(self):
        raise StopIteration

class MenuComponent(ABC):

    def add(self, menu_component: "MenuComponent"):
        raise NotImplementedError

    def remove(self, menu_component: "MenuComponent"):
        raise NotImplementedError

    def get_child(self, index: int):
        raise NotImplementedError

    def name(self):
        raise NotImplementedError

    def description(self):
        raise NotImplementedError

    def price(self):
        raise NotImplementedError

    def is_vegetarian(self) -> bool:
        raise NotImplementedError

    def print_component(self):
        raise NotImplementedError

    def create_iterator(self) -> Iterator:
        raise NotImplementedError

class MenuItem(MenuComponent):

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
    def is_vegetarian(self):
        return self._vegetarian

    def print_component(self):
        print(f" {self.name}")
        if self.is_vegetarian:
            print("(v)")
        print(f", {self.price}")
        print(f"    --- {self.description}")

    def create_iterator(self):
        return NullIterator()


class Menu(MenuComponent):

    def __init__(self, name: str, description: str):
        self._name = name
        self._description = description
        self._menu_components: list[MenuComponent] = []
        self.iterator = None


    def add(self, menu_component: "MenuComponent"):
        self._menu_components.append(menu_component)

    def remove(self, menu_component: "MenuComponent"):
        self._menu_components.remove(menu_component)

    def get_child(self, index: int):
        try:
            return self._menu_components[index]
        except (KeyError, IndexError):
            raise Exception("Invalid index for menu child")

    @property
    def name(self):
        return self._name

    @property
    def description(self):
        return self._description

    def print_component(self):
        print(f"\n {self.name}")
        print(f", {self.description}")
        print("----------------")
        menu_component_iterator = iter(self._menu_components)
        while True:
            try:
                menu_component = next(menu_component_iterator)
                menu_component.print_component()
            except StopIteration:
                break

    def create_iterator(self):
        if not self.iterator:
            self.iterator = CompositeIterator(iter(self._menu_components))
        return self.iterator

class Waitress:

    def __init__(self, all_menus: MenuComponent):
        self._all_menus = all_menus

    def print_menu(self):
        self._all_menus.print_component()

    def print_vegetarian_menu(self):
        all_menus_iterator = self._all_menus.create_iterator()

        print("----Vegetarian menu----")
        # breakpoint()
        for menu_component in all_menus_iterator:
            try:
                if menu_component and menu_component.is_vegetarian:
                    menu_component.print_component()
            except NotImplementedError as e:
                print("Some error: ", str(e))

def main():
    # Create individual menu items
    pancake = MenuItem("Pancake", "Delicious fluffy pancake", True, 2.99)
    waffle = MenuItem("Waffle", "Crispy Belgian waffle", True, 3.59)
    burger = MenuItem("Burger", "Beef burger with cheese", False, 5.99)
    salad = MenuItem("Salad", "Fresh garden salad", True, 4.49)

    # Create menus and add items
    breakfast_menu = Menu("BREAKFAST MENU", "Morning meals")
    breakfast_menu.add(pancake)
    breakfast_menu.add(waffle)

    lunch_menu = Menu("LUNCH MENU", "Afternoon meals")
    lunch_menu.add(burger)
    lunch_menu.add(salad)

    cafe_menu = Menu("CAFE MENU", "Dinner")
    dessert_menu = Menu("DESSERT MENU", "Dessert of course!")

    # Create top-level menu and combine all menus
    all_menus = Menu("ALL MENUS", "All available menus")
    all_menus.add(breakfast_menu)
    all_menus.add(lunch_menu)
    all_menus.add(cafe_menu)

    cafe_menu.add(MenuItem("Pasta", "Pasta not pizza!", False, 5.0))

    dessert_menu.add(MenuItem("Apple Pie", "Apple Pie", True, 5.9))
    cafe_menu.add(dessert_menu)

    # Create waitress and print menu
    waitress = Waitress(all_menus)
    waitress.print_menu()
    waitress.print_vegetarian_menu()

if __name__ == "__main__":
    main()