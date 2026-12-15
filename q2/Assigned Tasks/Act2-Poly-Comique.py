#1. Questions
# a. What is duck typing?
# Duck typing is a programming concept (where in summary, its "If it walks like 
# a duck and it quacks like a duck, then it must be a duck") where an object's 
# suitability is determined by the methods and attributes it has, rather than its explicit class 
# or inheritance hierarchy.
#
# b. What did Car need to have to work in the same loop as Dog and Cat without inheriting from Animal?
# It needed to define the same method name and signature that the 
# loop calls on Dog and Cat (for example, move() or speak(), accepting self and any expected arguments).

class Car:
    def move(self):
        print("The car drives on the road.")


class Boat:
    def move(self):
        print("The boat sails on water.")


class Drone:
    def move(self):
        print("The drone flies in the sky.")


def start_trip(vehicle):
    vehicle.move()


car = Car()
boat = Boat()
drone = Drone()

start_trip(car)
start_trip(boat)
start_trip(drone)

#3. How does the code in 2.2 demonstrate polymorphism?
#It shows polymorphism through duck typing: Car, Boat, and Drone don't share a parent class, 
#yet because they all define move(), the single start_trip(vehicle) 
#function can call vehicle.move() on any of them and get different, object-specific behavior.
