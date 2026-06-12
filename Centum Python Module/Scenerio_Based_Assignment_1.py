def calc_net_pay(basic_sal,grade, days_travelled, package_delivered, night_shift):
    if grade == "A1" or grade == "a1":
        bonus = 0.05 * basic_sal
    elif grade == "A2" or grade == "a2":
        bonus = 0.10 * basic_sal
    elif grade == "A3" or grade == "a3":
        bonus = 0.15 * basic_sal
    else:
        bonus = 0

    if basic_sal == 5000:
        package_pay = 50 * package_delivered
        travel_allowance = 75 * days_travelled
    elif basic_sal == 3000:
        package_pay = 30 * package_delivered
        travel_allowance = 65 * days_travelled
    else:
        package_pay = travel_allowance = 0

    if night_shift == 1:
        basic_sal += basic_sal * 0.10

    total_pay = basic_sal + package_pay + travel_allowance + bonus
    return total_pay

emp_type = input("Enter Employee Type (Permanent / Temporary) :").lower()
if emp_type == "permanent":
    basic_sal = 5000
elif emp_type == "temporary":
    basic_sal = 3000
else:
    print("Enter Correct Employee Type")
    quit()

grade = input("Enter Employee Grade :")
days_travelled = int(input("Enter the no. of days travelled :"))
package_delivered = int(input("Enter the no. of packages delivered :"))
night_shift = int(input("Enter 1 if employee do night shift :"))
net_salary = calc_net_pay(basic_sal, grade, days_travelled, package_delivered, night_shift)
print("Employee's Net Salary =", net_salary)