def calc_gross_salary(basic_sal):
    if basic_sal < 1500:
        hra = 0.10 * basic_sal
        da = 0.90 * basic_sal
    else:
        hra = 500
        da = 0.98 * basic_sal

    gross_sal = basic_sal + hra + da
    return gross_sal

basic_sal = int(input("Enter Employee's Basic Salary :"))
gross_salary = calc_gross_salary(basic_sal)
print("Employee's Gross Salary =", gross_salary)