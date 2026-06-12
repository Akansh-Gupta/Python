sub1 = int(input("Enter the marks of sub1 :"))
sub2 = int(input("Enter the marks of sub2 :"))
sub3 = int(input("Enter the marks of sub3 :"))
sub4 = int(input("Enter the marks of sub4 :"))
sub5 = int(input("Enter the marks of sub5 :"))

percentage = (sub1+sub2+sub3+sub4+sub5)/500*100
print("Percentage = ", percentage)
if percentage < 40:
    print("Fail")
elif percentage >= 40 and percentage < 50:
    print("Third division")
elif percentage >= 50 and percentage < 60:
    print("Second division")
elif percentage >= 60:
    print("First division")
else:
    print("Enter correct marks")
