C = int(input("Enter Cost Price :"))
S = int(input("Enter Selling Price :"))

Amt = S - C
if Amt < 0:
    print(-1)
else:
    print(1)

print(abs(Amt))
