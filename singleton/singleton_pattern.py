

class SingletonClassic:
    _uniqueInstance = None

    def __init__(self):
        raise RuntimeError("Init for this class is not allowed. Use instance method instead")

    @classmethod
    def instance(cls):
        if cls._uniqueInstance is None:
            cls._uniqueInstance = cls.__new__(cls)
        return cls._uniqueInstance

# class Singleton:
#     _uniqueInstance = None
#
#     def __new__(cls, *args, **kwargs):
#         if cls._uniqueInstance == None:
#             cls.uniqueInstance = super().__new__(cls)
#         return cls._uniqueInstance


class SingletonMeta(type):

    _instances = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            instance = super().__call__(*args, **kwargs)
            cls._instances[cls] = instance
        return cls._instances[cls]


class Singleton(metaclass=SingletonMeta):
    def some_business_logic(self):
        pass


new_single = Singleton()
new_single2 = Singleton()

print("Is singleton", new_single is new_single2)


class ChocolateBoiler:
    pass


# class Counter:
#     # count = 0  # static variable (class variable shared by all instances)
#
#     def __init__(self):
#         # Wrong way to modify static variable
#         breakpoint()
#         self.count += 1  # This creates an instance variable!
#
#         # Right way to modify static variable
#         Counter.count += 1
#
#
# # Create some counters
# c1 = Counter()
# print(Counter.count)  # Output: 1
#
# c2 = Counter()
# print(Counter.count)  # Output: 2
#
# # Let's check instance values
# print(c1.count)  # Output: 1
# print(c2.count)  # Output: 2