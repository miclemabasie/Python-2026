# Introduction to classes

# OOP - Object Oriented Programming
# Blue Prints for creating objects
# Classes are a big topic

Basic Syntax of a class

class Box:
    def __init__(self, l, w):
        self.l = l
        self.w = w

b1 = Box(3, 5)

<!-- Inheritance -->
classes can inherite from other classes and get all the features provided by those classes.

class Shape:
    def __init__(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    
When a child class inherites from a base class, all the attributes needed to create an object of the base class must be present when the child class is being instantiated, in the case where new attribute are to be added to the constructor of the child class, then the constructor must take into account the attributes going to the base class, this is usually done with the super key word

class Shape:
    def __init__(self, name):
        self.name = name

class Square(Shape):
    def __init__(self, name, l, w):
        super().__init__(name)
        self.l = l
        self.w = w

as seen above the super().__init__() is used to pass variables needed to instantiate the base object.

# Multiple inheritance
Inherit from multiple classes at the same time
An example of this will look like this.

class A:
    pass

class B:
    pass

class C(A, B):
    pass

say we have a method in class A and class B with the same name, then if that method is called inside the class C the one that gets executed is the class that came first in the inheritance, this is refered to Method Order Resolution.

# The underscore
Often ignored, multiple use cases
### Types
- _Single
- __Double
  - __Before
  - After__
  -  ```__Both__```

## Single _
The single underscore is used where we wish to skip a variable, this are variables that we never intent to use them, for example
for _ in range(0, 10):
    print("hello")

## Before (Single)
Internal use only, called a weak private, this refers to the scope at which a variable can be accessed when it has been declared inside a class

```python
class Person:
    _name = "Some name"

    def setName(self, name):
        self._name = name
```

## Before (Double)
Internal use onlu and it avoids conflict in a subclass and tells python to rewrite the name (Mangling)
```python 
class Person:
    #strong private

    def __tink(self):
        print("Thinking to my self")
    
    def work(self):
        self.__tink()
class Child(Person):
    def testDouble(self):
        self.__tink() # accessing the __ attrs or methods from person will not work in this.
```

__ attrs and methods are typically updated with the use of methods, where the update is being checked by the programmer exactly what is being set to the attr or method.

## After (Any)
class = Person() # this will not work in python because 'class' is a keyword in python
To work around this, we use after underscore in the variable name, eg.
class_ = Person()
so essentially this is used to avoid naming conflicts

## Before and After
Considered special o python, like the init and main function
so this are used to work with the python data model, such as:
```
    __repr__
    __str__
    __iter__
    __add__
    __call__
```
this type of naming convention simply means, do not access from outside and do not mangle it either.

# Decorators
A decorator is simply a function that is made the transform the behavior of another function
It taks another function as a parameter and changes what happens before and after that function is ran.
```python
# Everthing in python is an object
# That means functions can be used as objects
# So we can do some really cool things
# A decorator takes in a function, adds some functionality and returns it

# from deco2 import div

# create a smart div


def smart_div(func):

    # function to check if args are all ints
    def checkInt(arg):
        if type(arg) == int:
            return True

    def wrapper(a, b):
        if b == 0:
            return "Can not divide by zero"
        elif not checkInt(a) or not checkInt(b):
            return "All inputs must be of type integer"
        else:
            return func(a, b)

    return wrapper


# sdiv = smart_div(div)


def outline(func):
    def inner(*args, **kwargs):
        print("~" * 25)
        func(*args, **kwargs)
        print("+" * 25)

    return inner

# using the docorators
@smart_div
def div(a, b):
    return a / b


@outline
def display(msg):
    print(msg)


message = "IndentationError statement on line 1"
display(message)
# print(div(2, "this"))

```

# Iterators
So python provides a way of making our own custom object iterable by adding an ```__iter__``` method into our classes, an iterable object is that which a forloop can be used on, such as list, tuples, dictionaries and set.

```python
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
```

# Exceptions
Errors mostly occur at runtime, that is, they belong to an unchecked type.
Exceptions are the problems which can occur at runtime and compile time.
It mainly occurs in the code written by the developers.
Exceptions are divided into two categories such as 
checked exceptions and unchecked exceptions.