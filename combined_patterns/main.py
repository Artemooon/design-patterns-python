from combined_patterns.ducks.counting_duck_factory import CountingDuckFactory
from combined_patterns.duck_simulator import DuckSimulator

if __name__ == "__main__":
    duck_simulator = DuckSimulator()
    duck_factory = CountingDuckFactory()
    duck_simulator.simulate(duck_factory)
