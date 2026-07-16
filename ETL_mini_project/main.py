from functools import reduce
import json
import pandas as pd

# =====================================================
# Phase 1 : EXTRACT
# Read Employee Data from JSON File
# =====================================================

with open("json/employees.json", "r") as file:
    data = json.load(file)

print("Total Records:", len(data))

# Convert JSON into DataFrame
df = pd.DataFrame(data)

print("\nMissing Values:")
print(df.isnull())

# =====================================================
# Phase 2 : TRANSFORM
# Data Cleaning & Transformation
# =====================================================

for employee in data:

    # Remove leading & trailing spaces
    employee["name"] = employee["name"].strip()
    employee["department"] = employee["department"].strip()
    employee["email"] = employee["email"].strip()

    # Convert department into uppercase
    employee["department"] = employee["department"].upper()

    # Convert email into lowercase
    employee["email"] = employee["email"].lower()

    # Convert salary into float
    try:
        employee["salary"] = float(employee["salary"])
    except ValueError:
        employee["salary"] = 0.0

# =====================================================
# Remove Duplicate Employees using Employee ID
# =====================================================

seen_ids = set()
unique_emp = []

for emp in data:
    if emp["id"] not in seen_ids:
        unique_emp.append(emp)
        seen_ids.add(emp["id"])

# =====================================================
# Validate Email Address
# =====================================================

for employee in unique_emp:

    if "@" not in employee["email"] or "." not in employee["email"]:
        employee["email"] = "invalid_email"

# =====================================================
# Salary Increment (10%)
# =====================================================

for employee in unique_emp:

    employee["old_salary"] = employee["salary"]
    employee["increment"] = employee["salary"] * 0.10
    employee["new_salary"] = employee["salary"] + employee["increment"]

# =====================================================
# Best Employees (Rating >= 80)
# =====================================================

best_employees = []

for employee in unique_emp:

    if employee["rating"] >= 80:
        best_employees.append(employee)

# =====================================================
# Salary Increment using Map & Lambda
# =====================================================

updated_employees = list(
    map(
        lambda emp: {
            **emp,
            "salary": emp["salary"] * 1.10
        },
        unique_emp
    )
)

# =====================================================
# Total Incremented Salary using Reduce
# =====================================================

total_incremented_salary = reduce(
    lambda total, emp: total + emp["new_salary"],
    unique_emp,
    0
)

# =====================================================
# KPIs
# =====================================================

total_employees = len(unique_emp)

total_salary = sum(emp["salary"] for emp in unique_emp)

average_salary = total_salary / total_employees

highest_salary = max(emp["salary"] for emp in unique_emp)

lowest_salary = min(
    emp["salary"]
    for emp in unique_emp
    if emp["salary"] > 0
)

total_increment = sum(emp["increment"] for emp in unique_emp)

total_new_salary = sum(emp["new_salary"] for emp in unique_emp)

best_employee_count = len(best_employees)

average_rating = (
    sum(emp["rating"] for emp in unique_emp)
    / total_employees
)

invalid_email_count = sum(
    1
    for emp in unique_emp
    if emp["email"] == "invalid_email"
)

# =====================================================
# Display Cleaned Employee Data
# =====================================================

print("\n========== CLEANED EMPLOYEE DATA ==========\n")

for emp in unique_emp:
    print(emp)

# =====================================================
# Display Best Employees
# =====================================================

print("\n========== BEST EMPLOYEES ==========\n")

for emp in best_employees:
    print(emp)

# =====================================================
# Display Updated Employees (Map)
# =====================================================

print("\n========== UPDATED EMPLOYEES ==========\n")

for emp in updated_employees:
    print(emp)

# =====================================================
# Display KPIs
# =====================================================

print("\n========== EMPLOYEE KPIs ==========\n")

print("Total Employees          :", total_employees)
print("Total Salary             :", total_salary)
print("Average Salary           :", average_salary)
print("Highest Salary           :", highest_salary)
print("Lowest Salary            :", lowest_salary)
print("Total Increment          :", total_increment)
print("Total Incremented Salary :", total_incremented_salary)
print("Total New Salary         :", total_new_salary)
print("Best Employees           :", best_employee_count)
print("Average Rating           :", average_rating)
print("Invalid Email Count      :", invalid_email_count)

# =====================================================
# Phase 3 : LOAD
# Save Transformed Data
# =====================================================

with open("output/transformed_data.json", "w") as file:
    json.dump(unique_emp, file, indent=4)

print("\nTransformed data saved successfully!")

# =====================================================
# Save KPIs
# =====================================================

employee_kpi = {
    "Total Employees": total_employees,
    "Total Salary": total_salary,
    "Average Salary": average_salary,
    "Highest Salary": highest_salary,
    "Lowest Salary": lowest_salary,
    "Total Increment": total_increment,
    "Total Incremented Salary": total_incremented_salary,
    "Total New Salary": total_new_salary,
    "Best Employees": best_employee_count,
    "Average Rating": average_rating,
    "Invalid Email Count": invalid_email_count
}

with open("output/emp_KPI.json", "w") as file:
    json.dump(employee_kpi, file, indent=4)

print("Employee KPIs saved successfully!")