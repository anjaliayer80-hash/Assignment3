p=float(input("Enter the principal amount:"))
r=float(input("Enter the interset rate:"))
t=float(input("Enter the year:"))

si=(p*t*r/100)

total_amount=  p+si

print("Simple Interset:",si)
print("Total amount:", total_amount)