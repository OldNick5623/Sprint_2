class EmployeeSalary:
    hourly_payment = 400

    def __init__(self, name, hours, rest_days, email):
        self.name = name
        self.hours = hours
        self.rest_days = rest_days
        self.email = email

    @classmethod
    def get_hours(cls, name, rest_days, email):
        return cls(name, (7 - rest_days) * 8, rest_days, email)

    @classmethod
    def get_email(cls, name, hours, rest_days):
        return cls(name, hours, rest_days, f"{name}@email.com")

    @classmethod
    def set_hourly_payment(cls, new_hourly_payment):
        cls.hourly_payment = new_hourly_payment

    def salary(self):
        return self.hours * self.hourly_payment

EmployeeSalary.set_hourly_payment(300)

employee_salary1 = EmployeeSalary.get_email('Тимур', 15, 2)
print(employee_salary1.email)

employee_salary2 = EmployeeSalary.get_hours('Тимур', 3, 'abc')
print(employee_salary2.hours)

print(employee_salary1.salary())
print(employee_salary2.salary())


print(employee_salary1.hourly_payment)
print(employee_salary2.hourly_payment)

print(employee_salary1.hours)
print(employee_salary2.hours)

print(employee_salary1.__dict__)
print(employee_salary2.__dict__)