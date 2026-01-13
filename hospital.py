from abc import ABC, abstractmethod
class Person:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age
    def get_name(self):
        return self.__name

    def get_age(self):
        return self.__age

    def display_info(self):
        print(f"Name: {self.__name}")
        print(f"Age: {self.__age}")

class Employee(Person, ABC):
    def __init__(self, name, age, emp_id):
        super().__init__(name, age)
        self.emp_id = emp_id

    @abstractmethod
    def calculate_salary(self):
        pass

class Doctor(Employee):
    def __init__(self, name, age, emp_id, specialization, patients):
        super().__init__(name, age, emp_id)
        self.specialization = specialization
        self.patients = patients

    def calculate_salary(self):
        base_salary = 50000
        bonus = 1000 * self.patients
        return base_salary + bonus

    def display_doctor(self):
        self.display_info()
        print(f"Employee ID: {self.emp_id}")
        print(f"Specialization: {self.specialization}")
        print(f"Patients: {self.patients}")
        print(f"Total Salary: {self.calculate_salary()}")

doctor1 = Doctor(
    name="Dr. Ahmed",
    age=40,
    emp_id="D-101",
    specialization="Cardiologist",
    patients=20
)
doctor1.display_doctor()
