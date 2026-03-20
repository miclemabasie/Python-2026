# Class Inheritance

# Feline class


class Feline:

    def __init__(self, name):
        self.name = name
        print("Creating a feeline")

    def meow(self):
        print(f"{self.name}: meow")

    def setName(self, name):
        print(f"{self} setting name: {name}")
        self.name = name


# lion Class
class Lion(Feline):

    def roar(self):
        print(f"{self.name} roarr.")


class Tiger(Feline):

    def __init__(self):
        super().__init__("No name")
        print("Constructing a tiger")

    def stalk(self):
        print(f"{self.name} is stalking")

    def rename(self, name):
        super().setName(name)


c = Feline("kitty")
print(c)
c.meow()

l = Lion("Leo")
print(l)
l.meow()
l.roar()

t = Tiger()  # A feline with a different constructor
t.rename("Tonny")
t.stalk()
