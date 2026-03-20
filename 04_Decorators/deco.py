# Decorators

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
