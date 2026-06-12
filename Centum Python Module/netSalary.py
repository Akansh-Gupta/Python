def calc_net_salary(rank, basic_sal):
    if rank == 1:
        hra_percent = 0.09
        da_percent = 0.10
        pf_percent = 0.12
    elif rank == 2:
        hra_percent = 0.07
        da_percent = 0.40
        pf_percent = 0.12
    elif rank == 3:
        hra_percent = 0.05
        da_percent = 0.30
        pf_percent = 0.12
    else:
        print("Enter valid rank")
        return None
    hra = basic_sal * hra_percent
    da = basic_sal * da_percent
    pf = basic_sal * pf_percent

    net_sal = basic_sal + hra + da + pf
    return net_sal

rank = int(input("Enter your rank :"))
basic_sal = int(input("Enter your basic salary :"))

net_salary = calc_net_salary(rank, basic_sal)
if net_salary is not None:
    print("Net Salary = ", net_salary)
