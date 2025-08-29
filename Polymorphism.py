# Create a program vehicles with the same action like move().
class Vehicle:
    def move(self):
     print("Moving in a generic way")

# make each class define move() differently
class Car(Vehicle):
    def move(self):
        print("Driving")

class Plane(Vehicle):
    def move(self):
        print("Flying")

#  Polymorphism in action
vehicles = [Car(), Plane()]

for v in vehicles:
    v.move()