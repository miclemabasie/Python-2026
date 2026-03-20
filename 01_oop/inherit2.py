# Multiple inheritance
# inherite from multiple classes


class Vehicle:
    speed = 0

    def drive(self, speed):
        self.speed = speed
        print("Driving")

    def stop(self):
        self.speed = 0
        print("Stopped")

    def display(self):
        print(f"Driving atg {self.speed} speed")


# Feezer class
class Freezer:
    temp = 0

    def freeze(self, temp):
        self.temp = temp
        print("Freezing")

    def display(self):
        print(f"Freezing at {self.temp} temp")


class FreezerTruck(Vehicle, Freezer):
    def display(self):
        print(f"Is a vehicle: {issubclass(FreezerTruck, Vehicle)}")
        print(f"Is a freezer: {issubclass(FreezerTruck, Freezer)}")

        super(Freezer, self).display()  # works becuase of MRO
        super(Vehicle, self).display()  # fails because of MRO

        Freezer.display()
        Vehicle.display()


t = FreezerTruck()
t.drive(50)
t.freeze(-30)
print("-" * 30)
t.display()
