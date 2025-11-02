
from abc import ABC, abstractmethod
from datetime import datetime

# 1️⃣ ABSTRACTION & ENCAPSULATION
# ----------------------------------
class Employee(ABC):
    def __init__(self, emp_id, name, department):
        self.__emp_id = emp_id        # Encapsulation: private attribute
        self.__attendance = []        # Encapsulation: private list of attendance records
        self.name = name
        self.department = department


        # Getter for employee ID
    def get_emp_id(self):
        return self.__emp_id
    
    # Method to mark attendance
    def mark_attendance(self):
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.__attendance.append(current_time)
        print(f"{self.name} ({self.department}) marked attendance at {current_time}")

        # Getter for attendance records
    def get_attendance(self):
        return self.__attendance
    
    # Abstract method (forces subclasses to define how to calculate salary)
    @abstractmethod
    def calculate_salary(self):
        pass


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, monthly_salary):
        super().__init__(emp_id, name, department)
        self.monthly_salary = monthly_salary

        def calculate_salary(self):
        print(f"{self.name} is a full-time employee.")
        return self.monthly_salary
    

    class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked


     def calculate_salary(self):
        print(f"{self.name} is a part-time employee.")
        return self.hourly_rate * self.hours_worked
    

    def main():
    # Create employees
    emp1 = FullTimeEmployee("FT001", "John Doe", "Finance", 250000)
    emp2 = PartTimeEmployee("PT002", "Mary Jane", "HR", 3000, 40)


# Mark attendance
    emp1.mark_attendance()
    emp2.mark_attendance()

    # Display attendance records
    print("\n--- Attendance Records ---")
    for emp in [emp1, emp2]:
        print(f"{emp.name}: {emp.get_attendance()}")


    
# Calculate and display salaries (Polymorphism in action)
    print("\n--- Salary Details ---")
    for emp in [emp1, emp2]:
        print(f"{emp.name}'s Salary: ₦{emp.calculate_salary():,.2f}")


if __name__ == "__main__":
    main()