# Iterators
# Making counting simple

t = (1, 2, 3, 4)
for x in t:
    print(x)

people = ["Bryan", "Tammy", "Rango"]
i = iter(people)
print(next(i))
print(next(i))
print(next(i))
# print(next(i)) # will raise StopIteration error

# Iter Basic
# List, tuples, dictionaries and sets are all iterable objects
# Ther are iterable containers which you can get an iterator from.


# iterable class
import random


class Lotto:
    def __init__(self):
        self._max = 5

    def __iter__(self):
        """
        The yield statement suspends function's execution
        and sends a value back to the caller, but ratians enough
        state to enable functionto resume where it is left off
        """
        for _ in range(self._max):
            yield random.randrange(0, 100)

    def setMax(self, value):
        self._max = value


print("-" * 20)
lotto = Lotto()
lotto.setMax(20)
for x in lotto:
    print(x)
print("+" * 20)
