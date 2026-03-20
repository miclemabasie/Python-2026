# Pet shop application
# Acts like a mini inventory system
# Use what we have learned so far

import json
import os.path


class Inventory:
    pets = {}

    def __init__(self, shop_name):
        self.shop_name = shop_name
        print(f"Creating shop: {self.shop_name}")
        self.load()

    def add(self, key, qty):
        q = 0
        # check if the key is already present in the pets dictionary
        if key in self.pets.keys():
            v = self.pets[key]
            q = v + qty
        else:
            q = qty
        self.pets[key] = q
        print(f"Added {qty} {key}: total = {self.pets[key]}")

    def sell(self, key, qty):
        # check that the key exist in the pets
        if key in self.pets:
            if qty <= 0:
                print("Can not make a sale with quantity of 0")
                return "Invalid qty"
            # check if qty is available
            if qty <= self.pets[key]:
                # reduce by qty
                self.pets[key] = self.pets[key] - qty
            else:
                print("Quantity needed is unavailable at the moment")
                return "Insufficient stock"
        else:
            print("No pet found with such key")
            return "Pet not found"

    def remove(self, key):
        # Check if key exist
        if key in self.pets:
            del self.pets[key]
            print(f"Pet with key {key} has been successfully removed.")
        else:
            print(f"No pet found with given key {key}")

    def display(self):
        for key, value in self.pets.items():
            print(f"{key} = {value}")

    def save(self):
        print("Saving inventory")
        with open("inventory.txt", "w") as f:
            json.dump(self.pets, f)
        print("Saved")

    def load(self):
        print("Loading pets inventory.")
        if not os.path.exists("inventory.txt"):
            print("Skipping.., nothing to load")
            return
        with open("inventory.txt", "r") as f:
            self.pets = json.load(f)
        print("Loaded!")


def main():
    inv = Inventory("Mikipets")

    while True:
        action = input("Actions: add, remove, load, save, list, exit: ")

        if action == "exit":
            break
        elif action == "add":
            name = input("Enter name of pet: ")
            qty = int(input("Enter quantity of pets: "))
            if name and qty:
                inv.add(name, qty)
            else:
                print("Invalide or missing inputs.")
        elif action == "sell":
            name = input("Enter name of item to be sold: ")
            qty = int(input("Enter quantity: "))
            if name and qty:
                inv.sell(name, qty)
            else:
                print("Invalid or missing input.")
        elif action == "remove":
            name = input("Enter name of pet to remove: ")
            if name:
                inv.remove(name)
            else:
                print("Invalid or missing input")
        elif action == "list":
            inv.display()
        elif action == "load":
            inv.load()
        elif action == "save":
            inv.save()
    inv.save()


if __name__ == "__main__":
    main()
