
temperature = float(input("Body temperature (F): "))
platelets = int(input("Platelet count: "))
days = int(input("Days of fever: "))
rash = input("Skin rash (y/n): ").lower()

# Convert Fahrenheit to Celsius
celsius = (temperature - 32) * 5 / 9

print("Temperature:", round(celsius, 1), "C")

# Check risk level
if celsius >= 38 and platelets < 100000:
    print("HIGH risk: go to a hospital today")

elif celsius >= 38 and (days >= 3 or rash == "y"):
    print("MODERATE risk: get a blood test")

elif celsius >= 37.5:
    print("Mild fever: rest and drink fluids")

else:
    print("No fever")
