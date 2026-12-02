age=int(input("enter your age:"))
if age<18:
    print("not eligible to get the policy")
elif age<=30:
    premium=5000
    print("Rs.5000 through premium")
elif age<=45:
    premium=7000
    print("Rs.7000 credited through premium")
elif age<=60:
    premium=10000
    print("Rs.10000 credited through premium")
else:
    print("not eligible")
