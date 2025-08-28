# assignment1.py

# Base class
class Smartphone:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    def show_info(self):
        print(f"{self.brand} {self.model} costs ${self.price}")

    def call(self, number):
        print(f"Calling {number}...")

# Derived class (inherits Smartphone)
class SmartWatch(Smartphone):
    def __init__(self, brand, model, price, battery_life):
        super().__init__(brand, model, price)
        self.battery_life = battery_life  # extra attribute

    # Polymorphism: overriding show_info
    def show_info(self):
        print(f"{self.brand} {self.model} smartwatch costs ${self.price}, battery life: {self.battery_life}h")

# Test objects
phone = Smartphone("Apple", "iPhone 14", 999)
watch = SmartWatch("Apple", "Watch Series 9", 499, 24)

phone.show_info()
phone.call("123-456-7890")

watch.show_info()
watch.call("987-654-3210")