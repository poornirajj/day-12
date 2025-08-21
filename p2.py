from abc import ABC, abstractmethod

# Abstract base class
class Vehicle(ABC):
    total_rentals = 0  # class variable

    def __init__(self, vehicle_id, brand):
        self.vehicle_id = vehicle_id
        self.brand = brand
        self.is_rented = False

    @abstractmethod
    def calculate_rent(self, hours):
        pass

    def rent_vehicle(self):
        if self.is_rented:
            return f"Vehicle {self.vehicle_id} is already rented."
        self.is_rented = True
        Vehicle.total_rentals += 1
        return f"Vehicle {self.vehicle_id} has been rented."

    def return_vehicle(self):
        if not self.is_rented:
            return f"Vehicle {self.vehicle_id} was not rented."
        self.is_rented = False
        return f"Vehicle {self.vehicle_id} has been returned."

    @classmethod
    def get_total_rentals(cls):
        return f"Total rentals so far: {cls.total_rentals}"

    @staticmethod
    def validate_hours(hours):
        return hours > 0

# Subclass: Bike
class Bike(Vehicle):
    def __init__(self, vehicle_id, brand):
        super().__init__(vehicle_id, brand)

    def calculate_rent(self, hours):
        if not Vehicle.validate_hours(hours):
            return "Invalid number of hours."
        return hours * 10  # ₹10 per hour

# Subclass: Car
class Car(Vehicle):
    def __init__(self, vehicle_id, brand):
        super().__init__(vehicle_id, brand)

    def calculate_rent(self, hours):
        if not Vehicle.validate_hours(hours):
            return "Invalid number of hours."
        return hours * 50  # ₹50 per hour

# Customer class
class Customer:
    def __init__(self, name, customer_id):
        self.name = name
        self.customer_id = customer_id

    def get_details(self):
        return f"Customer ID: {self.customer_id}, Name: {self.name}"

# Rental class
class Rental:
    def __init__(self, customer, vehicle, hours):
        self.customer = customer
        self.vehicle = vehicle
        self.hours = hours

    def rent(self):
        status = self.vehicle.rent_vehicle()
        if "rented" in status:
            rent = self.vehicle.calculate_rent(self.hours)
            return (
                f"{status}\n"
                f"Customer: {self.customer.name}\n"
                f"Vehicle: {self.vehicle.brand} (ID: {self.vehicle.vehicle_id})\n"
                f"Hours: {self.hours}\n"
                f"Rent Amount: ₹{rent}"
            )
        return status

    def return_vehicle(self):
        return self.vehicle.return_vehicle()
