unit_elect=float(input("Enter used this month:"))
rate=9.5
service_charged=30

energy_cost=unit_elect*rate
print("Cost:", energy_cost)

total_bill=service_charged+energy_cost
print("bill:", total_bill)