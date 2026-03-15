import inspect

def print_object_tree(obj, indent=0, visited=None):
    if visited is None:
        visited = set()

    if id(obj) in visited:
        print(" " * indent + "<Recursion Detected>")
        return

    visited.add(id(obj))

    prefix = " " * indent
    if isinstance(obj, dict):
        for key, value in obj.items():
            print(f"{prefix}{key}:")
            print_object_tree(value, indent + 2, visited)
    elif isinstance(obj, (list, tuple, set)):
        for idx, item in enumerate(obj):
            print(f"{prefix}[{idx}]:")
            print_object_tree(item, indent + 2, visited)
    elif hasattr(obj, "__dict__"):
        print(f"{prefix}{obj.__class__.__name__}:")
        for attr, value in vars(obj).items():
            print(f"{prefix}  {attr}:")
            print_object_tree(value, indent + 4, visited)
    else:
        print(f"{prefix}{repr(obj)}")



class Address:
    def __init__(self, city, zip_code):
        self.city = city
        self.zip_code = zip_code

class User:
    def __init__(self, name, age, address):
        self.name = name
        self.age = age
        self.address = address

user = User("Alice", 30, Address("New York", "10001"))
print_object_tree(user)