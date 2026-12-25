# 30_VehicleManagement.py
# Description: A Vehicle Management system with inheritance hierarchy for different vehicle types (Car, Bike) with specific attributes
# Author: Kushal Karre
# Date: 2026-12-25

'''
Create a base class Vehicle with attributes like brand and model.
Create two subclasses Car and Bike that add extra attributes - seats (in Car) &
engine_cc (in Bike)
'''

class Vehicle :

    def __init__(self, brand, model):
        self._brand = brand
        self._model = model

class Car(Vehicle) :

    def __init__(self, brand, model, seats):
        super().__init__(brand,model)
        self.seats = seats
        
class Bike(Vehicle) :

    def __init__(self, brand, model, engine_cc):
        super().__init__(brand,model)
        self.engine_cc = engine_cc

mybike = Bike('Splender', 'Z', 125)      
