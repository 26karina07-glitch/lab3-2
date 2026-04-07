from enum import Enum
from abc import ABC, abstractmethod

# 1. Перелічуваний тип (Enum) для суворої типізації 
class FuelType(Enum):
    DIESEL = "Дизель"
    GASOLINE = "Бензин"
    ELECTRIC = "Електро"

# 2. Базовий клас 
class Vehicle(ABC):
    def __init__(self, model: str, fuel_type: FuelType, max_load: float):
        self.model = model
        self.fuel_type = fuel_type
        
        # Архітектурний краш-тест: валідація вантажопідйомності 
        if max_load <= 0:
            raise ValueError("Вантажопідйомність повинна бути додатною!")
        self.max_load = max_load  # кг
        self._current_load = 0.0

    def load_cargo(self, weight: float):
        """Метод валідації завантаження [cite: 247]"""
        if self._current_load + weight > self.max_load:
            raise ValueError(f"Перевантаження! Максимум: {self.max_load} кг")
        self._current_load += weight
        print(f"{self.model}: завантажено {weight} кг. Разом: {self._current_load} кг.")

    @abstractmethod
    def calculate_delivery_cost(self, distance: float) -> float:
        """Поліморфний метод (буде перевизначений) [cite: 13, 244]"""
        pass

    def get_info(self) -> str:
        return f"{self.model} ({self.fuel_type.value}) | Вантаж: {self._current_load}/{self.max_load} кг"

# 3. Класи-нащадки (Наслідування та Поліморфізм) 
class Truck(Vehicle):
    def __init__(self, model: str, fuel_type: FuelType, max_load: float, axles: int):
        # Використання super().__init__ 
        super().__init__(model, fuel_type, max_load)
        self.axles = axles

    def calculate_delivery_cost(self, distance: float) -> float:
        # Специфіка: вантажівки мають фіксовану ставку + за кожну вісь 
        return (distance * 20) + (self.axles * 50)

class Van(Vehicle):
    def calculate_delivery_cost(self, distance: float) -> float:
        # Специфіка: буси дешевші в обслуговуванні 
        return distance * 12.5

# 4. Клас-менеджер (Композиція) 
class FleetManager:
    def __init__(self):
        # Контейнер для зберігання об'єктів базового класу 
        self._vehicles = []

    def add_vehicle(self, vehicle: Vehicle):
        """Додавання об'єкта до списку [cite: 246]"""
        self._vehicles.append(vehicle)
        print(f"Додано в автопарк: {vehicle.get_info()}")

    def show_fleet_report(self, distance: float):
        """Вивід інформації про всі об'єкти [cite: 246]"""
        print(f"\n--- Звіт автопарку для дистанції {distance} км ---")
        for v in self._vehicles:
            cost = v.calculate_delivery_cost(distance)
            print(f"{v.get_info()} | Вартість доставки: {cost} грн")

# Демонстрація роботи програми
if __name__ == "__main__":
    manager = FleetManager()
    
    try:
        heavy_truck = Truck("Volvo FH16", FuelType.DIESEL, 20000, axles=4)
        delivery_van = Van("Mercedes Sprinter", FuelType.DIESEL, 2500)
        
        # Робота з об'єктами
        heavy_truck.load_cargo(15000)
        delivery_van.load_cargo(1000)
        
        # Додавання в менеджер
        manager.add_vehicle(heavy_truck)
        manager.add_vehicle(delivery_van)
        
        # Демонстрація поліморфізму 
        manager.show_fleet_report(100)
        
        # Архітектурний краш-тест: спроба перевантаження 
        print("\n--- Тест перевантаження ---")
        delivery_van.load_cargo(3000) 
        
    except ValueError as e:
        print(f"Помилка валідації: {e}")