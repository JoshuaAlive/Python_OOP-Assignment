#  Assignment 1: Design Your Own Class - Smartphone class
class Smartphone:
    def __init__(self, brand, model, battery):
        self.brand = brand
        self.model = model
        self.battery = battery   # in percentage

    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")

    def charge(self, amount):
        self.battery = min(100, self.battery + amount)
        print(f"{self.brand} {self.model} charged. Battery at {self.battery}%")

# Inheritance: GamingSmartphone
class GamingSmartphone(Smartphone):
    def __init__(self, brand, model, battery, gpu):
        super().__init__(brand, model, battery)
        self.gpu = gpu

    def play_game(self, game):
        if self.battery > 10:
            self.battery -= 10
            print(f"Playing {game} on {self.brand} {self.model} with {self.gpu} GPU! Battery left: {self.battery}%")
        else:
            print("Battery too low to play games!")
            
# Example usage
phone1 = Smartphone("Samsung", "S23", 50)
phone1.call("08012345678")
phone1.charge(30)

gaming_phone = GamingSmartphone("Asus", "ROG 6", 80, "Adreno 730")
gaming_phone.play_game("PUBG")
gaming_phone.call("09098765432")



# Activity 2: Polymorphism Challenge
class Vehicle:
    def move(self):
        pass  # abstract idea, not defined here

class Car(Vehicle):
    def move(self):
        print("🚗 Driving on the road")

class Plane(Vehicle):
    def move(self):
        print("✈️ Flying in the sky")

class Boat(Vehicle):
    def move(self):
        print("⛵ Sailing on water")

# Example usage
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()

