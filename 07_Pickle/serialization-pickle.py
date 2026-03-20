#!/usr/bin/env python3

# Pickle

# Serializing Objects
# Saving and loading objects and their states
# python data types, and top level clases

import pickle


def outline(func):
    def inner(*args, **kwargs):
        print("-" * 20)
        func(*args, **kwargs)
        print("-" * 20)

    return inner


class Cat:
    def __init__(self, name, age, info):
        self._name = name
        self._age = age
        self._info = info

    # @outline
    def display(self, msg=""):
        print(msg)
        print(f"{self._name} is a{self._age} year old cat.")
        for k, v in self._info.items():
            print(f"{k} = {v}")


kitty = Cat("Kitty", 15, {"color": "black", "weight": 15, "loves": "eating"})
kitty.display("Kitty is alive and kicking.")

sc = pickle.dumps(kitty)
print(sc)


with open("07_Pickle/cat.txt", "wb") as f:
    pickle.dump(kitty, f)


# Deserialize the data
mycat = pickle.loads(sc)
print("from string")
mycat.display("Test Cat from file.")

with open("07_Pickle/cat.txt", "rb") as f:
    cat = pickle.load(f)


print(cat.display("someinfo"))
