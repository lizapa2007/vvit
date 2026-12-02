from models.vehicle import Vehicle

car1 = Vehicle("Toyota", "Camry", 2024)
car2 = Vehicle("Lada", "Vesta", 2023)

print(car1.get_info())
print(car2.get_info())

car1.accelerate(60)
print("car1 после accelerate(60):", car1._speed)

car1.brake(20)
print("car1 после brake(20):", car1._speed)

car1.brake(100)
print("car1 после brake(100):", car1._speed)

car2.accelerate(40)
print("car2 после accelerate(40):", car2._speed)

car2.stop()
print("car2 после stop():", car2._speed)