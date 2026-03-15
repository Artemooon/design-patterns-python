from typing import Any
import sys

# def hash_function(key: Any):
#     return sum(ord(char) for char in repr(key))

def hash_function(key: Any):
    converted_key = repr(key)
    return sum(index * ord(char) for index, char in enumerate(converted_key, start=1))

print(hash_function("Lorem"))
print(hash_function("meroL"))
print(hash_function(123))
print(hash_function("123"))
print(hash_function(None))

print("max size:", sys.hash_info.algorithm)