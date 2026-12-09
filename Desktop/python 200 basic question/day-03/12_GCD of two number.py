a=int(input("enter first num:"))
b=int(input("enter second num:"))
while b!=0:
    a,b=b,a%b
print("GCD:",abs(a))