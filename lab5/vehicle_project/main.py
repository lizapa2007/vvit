from models.vehicle import Vehicle

car1 = Vehicle("Toyota", "Camry", 2024)
car2 = Vehicle("Lada", "Vesta", 2023)

car1.accelerate(60)
car1.brake(20)
car2.accelerate(30)

print(car1)
print(car2)
print(f"В гараже: {car1}")