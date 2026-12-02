
temps = [18.5, 21.0, 22.4, 19.8, 24.1, 25.3, 20.2]

rain = [0, 12.5, 70.2, 118.0, 3.4, 0, 66.0]

# Calculate average temperature
average = sum(temps) / len(temps)

print("Average temperature:", round(average, 2), "C")

# Find hottest temperature
hottest = max(temps)

day = temps.index(hottest) + 1

print("Hottest:", hottest, "C on day", day)

# Sort temperature without changing original list
print("Sorted:", sorted(temps))

# Print last three days
print("Last 3 days:", temps[-3:])

# Find days above average
above_average = [i + 1 for i in range(len(temps))
                 if temps[i] > average]

print("Days above average:", above_average)

# Find heavy rainfall days
heavy_rain = [i + 1 for i in range(len(rain))
              if rain[i] >= 64.5]

print("Heavy rain days (>= 64.5 mm):", heavy_rain)

# Count dry days
dry_days = rain.count(0)

# Calculate total rainfall
total_rain = sum(rain)

print("Dry days:", dry_days, "| total rain:", total_rain, "mm")

# Add day 8 data
temps.append(23.0)
rain.append(80.5)

print("After adding day 8:", len(temps),
      "days, wettest:", max(rain), "mm")
