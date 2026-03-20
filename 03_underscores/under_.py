# The underscore

## Single _

for _ in range(0, 10):
    print("hello")

## Before (Single)


class Person:
    _name = "Some name"

    def setName(self, name):
        self._name = name


## Before (Double)
class Person:
    # strong private

    def __tink(self):
        print("Thinking to my self")

    def work(self):
        self.__tink()


class Child(Person):
    def testDouble(self):
        self.__tink()  # accessing the __ attrs or methods from person will not work in this.
