from combined_patterns.observer.observers import Quackologist
from combined_patterns.ducks.concrete_goses import GooseToDuckAdapter, Goose
from combined_patterns.ducks.flock_composite import Flock
from combined_patterns.ducks.quack_counter_decorator import QuackCounter
from combined_patterns.observer.interfaces import Quackable
from combined_patterns.ducks.abstract_duck_factory import AbstractDuckFactory

class DuckSimulator:
    def simulate(self, duck_factory: AbstractDuckFactory):
        mallard_duck = duck_factory.create_mallard_duck()
        redhead_duck = duck_factory.create_redhead_duck()
        duck_call = duck_factory.create_duck_call()
        rubber_duck = duck_factory.create_rubber_duck()
        goose_duck = GooseToDuckAdapter(Goose())

        flock_of_ducks = Flock()
        flock_of_ducks.add(mallard_duck)
        flock_of_ducks.add(redhead_duck)
        flock_of_ducks.add(duck_call)
        flock_of_ducks.add(rubber_duck)
        flock_of_ducks.add(goose_duck)

        flock_of_mallards = Flock()
        for _ in range(4):
            flock_of_mallards.add(duck_factory.create_mallard_duck())

        flock_of_ducks.add(flock_of_mallards)

        print("Duck Simulator with observer")

        quackologist = Quackologist()
        flock_of_ducks.add_observer(quackologist)

        print("Duck Simulator: Whole Flock Simulation")
        self._simulate(flock_of_ducks)

        print("Duck Simulator: Mallard Flock Simulation")
        self._simulate(flock_of_mallards)


        print(f"Ducks quacked: {QuackCounter.get_quacks_count()} times")

    def _simulate(self, duck: Quackable):
        duck.quack()
