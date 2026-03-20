# The Cat class

# self is the first param
# It is equal to 'this' in other languages
# Instance = created


class Cat:
    name = ""
    age = 0
    color = ""

    def __init__(self, name, age=0, color="white") -> None:
        self.name = name
        self.age = age
        self.color = color
        print(f"The constructor for {self.name}")

    def meow(self):
        print(f"{self.name} says meoww")

    def sleep(self):
        print(f"{self.name} zzzzz")

    def hungry(self):
        print(f"{self.name} meowww")

    def eat(self):
        print(f"{self.name} num num num")

    def description(self):
        print(f"{self.name} is a {self.color} cat, who is {self.age} year(s) old")
