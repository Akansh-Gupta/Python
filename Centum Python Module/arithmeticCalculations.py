no1 = int(input("Enter 1st num :"))
no2 = int(input("Enter 2nd num :"))

print("Addition =", no1 + no2)
print("Subtraction =", no1 - no2)
print("Multiplication =", no1 * no2)

if no2 == 0:
    print("Denominator cannot be zero")
else:
    print("Division =", no1 / no2)
    print("Floor Division =", no1 // no2)
    print("Modulo =", no1 % no2)
