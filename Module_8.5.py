"""Smart Vehicle Classifier
THis project simulates a simple AI-based vehicle classifier using OOP.
It demonstrates inheritance, prtotected and private members, method overriding and encapsulation.
The program manages two types of vehicles: car and bike. Each class inehrits from a base class vehicle.vehicles
A simple classifier method predicts the type of vehicle based on its speed threshold.
Task:
Design and implement a simple program that classifies vehicles based on their type and speed using oop principles.

1. create a base class vehicle that stores vehicle type, name and speed.

2.Use protected and private attributes in the base class to demonstrate encapsulation.

3. Implement a method classify() that categorizes vehicles as high-speed vehicle
 if the speed is greater than 100,otherwise normal vehicle.

4. derive two sublasses car and bike from vehicle. each should override the show_info() method to 
display detailed information.

5. Read multiple inputs representing different vehicles, 
create corresppnding objects and print their details along with their classification results.result"""

class Vehicle:
    def __init__(self,vehicle_type,name,speed):
        self.vehicle_type=vehicle_type
        self.__name=name
        self.__speed=speed

    def classify(self):
        if self.__speed>100:
            return "High speed Vehicle"
        else:
            return "Normal vehicle"
        # return "High-speed vehicle" if self._speed > 1000 else "Normal vehicle"

    def get_name(self):
        return self.__name
    
    def get_speed(self):
        return self.__speed

    def show_info(self):
        print(f"Vehicle type: {self.vehicle_type}")
        print(f"Speed:{self.__speed}km/h")

class Car(Vehicle):
    def __init__(self,vehicle_type,name,speed):
        super().__init__(vehicle_type,name,speed)

    def show_info(self):
        print(f"Car type: {self.vehicle_type}")
        print(f"Car name: {self.get_name()}")
        print(f"Car speed: {self.get_speed()}")
        print(f"Predicted: {self.classify()}")


class Bike(Vehicle):
    def __init__(self,vehicle_type,name,speed):
        super().__init__(vehicle_type,name,speed)

    
    def show_info(self):
        print(f"Bike type: {self.vehicle_type}")
        print(f"Bike name: {self.get_name()}")
        print(f"Bike speed: {self.get_speed()}")
        print(f"Predicted: {self.classify()}")


       
car1=Car("Car","Toyota",150)
car2=Bike("Bike","Yamaha",80)

car1.show_info()
car2.show_info()

