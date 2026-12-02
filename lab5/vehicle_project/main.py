from garage import Garage
from models.vehicle import Vehicle
from models.car import Car
from models.truck import Truck
from models.motorcycle import Motorcycle
from models.bus import Bus


def main():
    print("1. Абстрактный класс")
    try:
        Vehicle("Lada", "Vesta", 2023)
    except TypeError as error:
        print("Ошибка:", error)

    print()
    print("2. Скорость и инкапсуляция")
    car = Car("Toyota", "Camry", 2024, 4)
    car.accelerate(60)
    car.brake(20)
    print(car)
    try:
        car.speed = -10
    except ValueError as error:
        print("Ошибка:", error)

    print()
    print("3. Полиморфизм")
    vehicles = [
        car,
        Truck("КАМАЗ", "54901", 2023, 20),
        Motorcycle("Урал", "Турист", 2022, True),
        Bus("ЛиАЗ", "5292", 2021, 110, 15),
    ]
    for vehicle in vehicles:
        print(vehicle.move())
        print("   ", vehicle.get_info())

    print()
    print("4. Гараж")
    garage = Garage()
    for vehicle in vehicles:
        garage.add_vehicle(vehicle)
    garage.add_vehicle(Car("Toyota", "RAV4", 2022, 5))
    garage.show_all()

    found = garage.find_by_brand("Toyota")
    print("Найдено Toyota:", len(found))

    garage.remove_vehicle(car)
    print("После удаления Camry:")
    garage.show_all()


if __name__ == "__main__":
    main()