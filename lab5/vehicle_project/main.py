from garage import Garage
from models.car import Car
from models.truck import Truck
from models.motorcycle import Motorcycle

garage = Garage()
car = Car("Toyota", "Camry", 2024, 4)
garage.add_vehicle(car)
garage.add_vehicle(Truck("КАМАЗ", "54901", 2023, 20))
garage.add_vehicle(Motorcycle("Урал", "Турист", 2022, True))
garage.add_vehicle(Car("Toyota", "RAV4", 2022, 5))

car.accelerate(40)

print("Все транспортные средства:")
garage.show_all()

print()
found = garage.find_by_brand("Toyota")
print("Найдено Toyota:", len(found))
for vehicle in found:
    print(vehicle)

print("Найдено BMW:", garage.find_by_brand("BMW"))
print()
garage.remove_vehicle(car)
garage.remove_vehicle(car)
print("После удаления Camry:")
garage.show_all()