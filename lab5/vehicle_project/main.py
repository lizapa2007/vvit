from models.vehicle import Vehicle
from models.car import Car
from models.truck import Truck
from models.motorcycle import Motorcycle

try:
    lada = Vehicle("Lada", "Vesta", 2023)
except TypeError as error:
    print("Ошибка:", error)

car = Car("Toyota", "Camry", 2024, 4)
truck = Truck("КАМАЗ", "54901", 2023, 20)
moto = Motorcycle("Урал", "Турист", 2022, True)

print(car.move())
print(truck.move())
print(moto.move())
