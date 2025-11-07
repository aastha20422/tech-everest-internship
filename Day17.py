#1. Create a  Car  class with attributes like brand, speed, etc. 
# 2. Add methods to start and stop car.

class Car:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

    def start(self):
        print(self.brand + " car has started")

    def stop(self):
        print(self.brand + " car has stopped")


my_car = Car("Toyota", 120)
my_car.start()
print("Speed:", my_car.speed, "km/h")
my_car.stop()
