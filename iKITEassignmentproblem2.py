#Problem-2
print("Problem-2")
year=int(input("enter year to find whether its leap year"))
if year%100!=0:
    if year%4==0:
        print("LEAP YEAR")
    else:
        print("NOT A LEAP YEAR")
else:    
    if year%400==0:
        print("LEAP YEAR")
    else:
        print("NOT A LEAP YEAR")

