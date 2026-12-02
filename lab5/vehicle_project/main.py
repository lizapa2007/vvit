from models.car import Car

car = Car("Toyota", "Camry", 2024, 4)

print("Дверей:", car.doors)
print(car.get_info())

car.accelerate(40)
car.brake(10)
print("Скорость:", car.speed)

print(car)