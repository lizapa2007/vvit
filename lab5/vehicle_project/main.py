from models.vehicle import Vehicle

car = Vehicle("Toyota", "Camry", 2024)

car.accelerate(60)
print("После accelerate(60):", car.speed)

car.brake(20)
print("После brake(20):", car.speed)

car.speed = 30
print("После car.speed = 30:", car.speed)

try:
    car.speed = -20
except ValueError as error:
    print("Ошибка:", error)

try:
    car.accelerate(-50)
except ValueError as error:
    print("Ошибка:", error)

print("Итоговая скорость:", car.speed)