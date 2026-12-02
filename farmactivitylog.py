
# Create and write the file
with open("farm_log.txt", "w", encoding="utf-8") as file:

    file.write("2026-11-01,Tomato,Watering,2\n")
    file.write("2026-11-01,Cauliflower,Weeding,3\n")
    file.write("2026-11-02,Tomato,Fertilizer,1\n")
    file.write("2026-11-03,Cauliflower,Harvest,4\n")


# Append today's work
with open("farm_log.txt", "a", encoding="utf-8") as file:

    file.write("2026-11-04,Tomato,Harvest,5\n")


# Dictionary to store crop hours
crop_hours = {}

harvest_days = []

# Read file line by line
with open("farm_log.txt", "r", encoding="utf-8") as file:

    for line in file:

        parts = line.strip().split(",")

        date = parts[0]
        crop = parts[1]
        activity = parts[2]
        hours = int(parts[3])

        if crop in crop_hours:
            crop_hours[crop] = crop_hours[crop] + hours
        else:
            crop_hours[crop] = hours

        if activity == "Harvest":
            harvest_days.append(date + " " + crop)


# Print results
print("Hours per crop:", crop_hours)

print("Harvest days:", harvest_days)


# Count file entries
with open("farm_log.txt", "r", encoding="utf-8") as file:

    entries = file.readlines()

print("Entries in log:", len(entries))
