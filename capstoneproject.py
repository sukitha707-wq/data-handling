employees = [
    {"name": "Arun", "department": "IT", "salary": 30000},
    {"name": "Bala", "department": "HR", "salary": 45000},
    {"name": "Charan", "department": "IT", "salary": 50000},
    {"name": "David", "department": "Sales", "salary": 60000},
    {"name": "Ezhil", "department": "HR", "salary": 35000}
]

total = 0
departments = {}

print("Employee Details:")

for emp in employees:
    print(emp["name"], emp["department"], emp["salary"])
    total += emp["salary"]

    dept = emp["department"]
    departments[dept] = departments.get(dept, 0) + 1

average = total / len(employees)

print("\nAverage Salary:", average)

print("\nDepartment Count:")
for dept, count in departments.items():
    print(dept, ":", count)

print("\nEmployees Above 40000:")
for emp in employees:
    if emp["salary"] > 40000:
        print(emp["name"], emp["salary"])

with open("employee_report.txt", "w") as file:
    file.write("Employee Data Analysis Report\n")
    file.write("Average Salary: " + str(average) + "\n")

    for emp in employees:
        if emp["salary"] > 40000:
            file.write(emp["name"] + " " + str(emp["salary"]) + "\n")

print("\nReport saved successfully")