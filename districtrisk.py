
import json

# Given district data
districts = [
    {"name": "Sunsari", "rain_mm": 145, "temp_c": 31, "humidity": 85},
    {"name": "Dang", "rain_mm": 10, "temp_c": 36, "humidity": 22},
    {"name": "Kaski", "rain_mm": "NA", "temp_c": 24, "humidity": 70},
    {"name": "Jumla", "rain_mm": 5, "temp_c": 12},
    {"name": "Chitwan", "rain_mm": 70, "temp_c": 33, "humidity": 28}
]

# Save data in JSON file
with open("districts.json", "w", encoding="utf-8") as file:

    json.dump(districts, file, indent=4)


# Load JSON file
try:

    with open("districts.json", "r", encoding="utf-8") as file:

        data = json.load(file)

except FileNotFoundError:
    print("Error: districts.json file not found")
    data = []

except json.JSONDecodeError:
    print("Error: Invalid JSON data")
    data = []


# Store risk results
risk_summary = []

# Check each district
for district in data:

    try:

        name = district["name"]
        rain = float(district["rain_mm"])
        temp = district["temp_c"]
        humidity = district["humidity"]

        # Find flood risk
        if rain >= 100:
            flood_risk = "High"

        elif rain >= 50:
            flood_risk = "Medium"

        else:
            flood_risk = "Low"

        # Find fire risk
        if temp > 30 and humidity < 30:
            fire_risk = "High"

        else:
            fire_risk = "Low"

        # Store result
        result = {
            "district": name,
            "flood_risk": flood_risk,
            "fire_risk": fire_risk
        }

        risk_summary.append(result)

        print(result)

    except ValueError:
        print("Skipped", name,
              ": rain value", repr(district["rain_mm"]),
              "is not a number")

    except KeyError as error:
        print("Skipped", district.get("name", "Unknown"),
              ": missing", repr(str(error)))


# Save risk summary in JSON file
with open("risk_summary.json", "w", encoding="utf-8") as file:

    json.dump(risk_summary, file, indent=4)

print("Saved", len(risk_summary), "districts to risk_summary.json")
