from abc import ABC, abstractmethod

# Abstract Class
class Person(ABC):
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @abstractmethod
    def get_details(self):
        pass

# Doctor Class
class Doctor(Person):
    def __init__(self, name, age, specialization):
        super().__init__(name, age)
        self.specialization = specialization

    def get_details(self):
        return f"Dr. {self.name}, Age: {self.age}, Specialization: {self.specialization}"

# Patient Class
class Patient(Person):
    def __init__(self, name, age, ailment):
        super().__init__(name, age)
        self.ailment = ailment

    def get_details(self):
        return f"Patient: {self.name}, Age: {self.age}, Ailment: {self.ailment}"

# Appointment Class (Aggregation of Doctor and Patient)
class Appointment:
    def __init__(self, patient: Patient, doctor: Doctor, date: str):
        self.patient = patient
        self.doctor = doctor
        self.date = date

    def book(self):
        return f"Appointment booked:\n{self.patient.get_details()}\nWith: {self.doctor.get_details()}\nOn: {self.date}"

# Prescription Class
class Prescription:
    def __init__(self, appointment: Appointment, medicines: list):
        self.appointment = appointment
        self.medicines = medicines

    def generate(self):
        meds = ', '.join(self.medicines)
        return (
            f"Prescription:\n"
            f"{self.appointment.patient.name} is prescribed:\n"
            f"{meds}\n"
            f"Prescribed by: Dr. {self.appointment.doctor.name}\n"
            f"Date: {self.appointment.date}"
        )
