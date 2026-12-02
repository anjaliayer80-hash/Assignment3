
import csv

# Road project data
roads = [
    ["Mid-Hill Link", "Kaski", 42, 120, 96, 85],
    ["Valley Ring Road", "Kathmandu", 27, 300, 210, 60],
    ["Terai Feeder", "Bara", 18, 40, 44, 100],
    ["Mountain Access", "Solukhumbu", 35, 150, 30, 15]
]

# Create CSV file
with open("roads.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow(["project", "district", "length_km",
                     "budget_crore", "spent_crore", "progress"])

    writer.writerows(roads)


# Read CSV file and create report
with open("roads.csv", "r", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    report = []

    for row in reader:

        project = row["project"]
        length = float(row["length_km"])
        budget = float(row["budget_crore"])
        spent = float(row["spent_crore"])
        progress = int(row["progress"])

        # Calculate cost per km
        cost_per_km = budget / length

        # Find project status
        if progress == 100:
            status = "Completed"

        elif progress >= 50:
            status = "On track"

        else:
            status = "Delayed"

        # Check over budget
        if spent > budget:
            over_budget = "YES"
        else:
            over_budget = "no"

        print(project, round(cost_per_km, 2),
              "crore/km", status,
              "over budget:", over_budget)

        # Store report data
        report.append({
            "project": project,
            "cost_per_km": round(cost_per_km, 2),
            "status": status,
            "over_budget": over_budget
        })


# Save report in a new CSV file
with open("roads_report.csv", "w", newline="", encoding="utf-8") as file:

    fieldnames = ["project", "cost_per_km", "status", "over_budget"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()

    writer.writerows(report)

print("Saved roads_report.csv with", len(report), "projects")
