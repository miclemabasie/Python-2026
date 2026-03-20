# Exceptions
# Bad things happen, we need to know how to handle them

"""
Errors mostly occur at runtime, that is, they belong to an unchecked type.
Exceptions are the problems which can occur at runtime and compile time.
It mainly occurs in the code written by the developers.
Exceptions are divided into two categories such as 
checked exceptions and unchecked exceptions.
"""


# simple decorator
def outline(func):
    def inner(*args, **kwargs):
        print("-" * 20)
        print(f"Function: {func.__name__}")
        func(*args, **kwargs)
        print("+" * 20)

    return inner


class ZeroParamException(Exception):
    def __init__(self, msg):
        print(msg)


# Try, Except and Finally
@outline
def test_one(x, y):
    try:
        # attempt
        assert x > 0
        assert y > 0
    except AssertionError:
        print(f"Failed to start x:{x}, y:{y}.")
    except Exception as e:
        # catch
        print(f"Something had happend x:{x}, y:{y}, Error: {e}")
    else:
        # Trusted code
        z = x / y
        print(f"Result: {z}")
    finally:
        # clean up code
        print("complete.")


# test_one(3, 4)
# test_one(53, 0)
# test_one(23, "cat")

# To learn more about python exceptions
# https://docs.python.org/3/library/exceptions.html


@outline
def adder(x, y):
    try:
        if x == 0 or y == 0:
            raise ZeroParamException("Function arguments can not be zero.")
        z = x / y
        print(f"Result: {x}")
    except Exception as e:
        print(f"Something bad happened X:{x}, Y:{y} error:{e}")
    finally:
        print(f"Done computing {x}/{y}")


adder(3, 4)
adder(53, 0)
# test_one(23, "cat")
