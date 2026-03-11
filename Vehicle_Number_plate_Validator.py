a = input("Enter your Vehicle Number Plate: ").strip().upper()

s = a[0:2]
r = a[2:4]
se = a[4:6]
num = a[6:]

if s.isalpha() and r.isdigit() and se.isalpha() and num.isdigit():
    print("Your Vehicle Number Plate is Valid")
else:
    print("Your Vehicle Number Plate is Invalid")