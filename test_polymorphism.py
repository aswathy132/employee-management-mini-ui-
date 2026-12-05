from emp import Employee
from developer import Developer
from manager import Manager

employees = [

     Employee(101,"john","john@example.com"),
     Developer(201,"peter","peter@gmail.com","python"),
     Manager(301,"david","david@gmail.com","python",5)
]
for emp in employees:
     print(employee.display_details())