
# Function using loop
def future_price(price, rate, years):

    for i in range(years):
        price = price * (1 + rate / 100)

    return price


# Recursive function
def future_price_rec(price, rate, years):

    if years == 0:
        return price

    return future_price_rec(price * (1 + rate / 100),
                            rate, years - 1)


# Function to calculate growth rate
def growth_rate(old, new):

    growth = ((new - old) / old) * 100

    return growth


# Calculate momo price
price = future_price(150, 6.5, 5)

print("Momo plate Rs 150 after 5 years at 6.5%:",
      round(price, 2))


# Calculate using recursion
price2 = future_price_rec(150, 6.5, 5)

print("Same answer with recursion:", round(price2, 2))


# GDP and inflation data
gdp = {
    2021: 36.9,
    2022: 39.5,
    2023: 40.8,
    2024: 42.9
}

inflation = {
    2022: 7.7,
    2023: 5.4,
    2024: 4.1
}


# Calculate growth for each year
for year in inflation:

    old_gdp = gdp[year - 1]
    new_gdp = gdp[year]

    growth = growth_rate(old_gdp, new_gdp)

    real_growth = growth - inflation[year]

    print(year, ": GDP growth", round(growth, 2),
          "%, inflation", inflation[year],
          "%, real growth", round(real_growth, 2), "%")
