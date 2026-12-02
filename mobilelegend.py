
heroes = {
    "Layla": {"role": "Marksman", "matches": 40, "wins": 26},
    "Tigreal": {"role": "Tank", "matches": 25, "wins": 12},
    "Gusion": {"role": "Assassin", "matches": 32, "wins": 21},
    "Miya": {"role": "Marksman", "matches": 18, "wins": 8}
}

best_hero = ""
best_rate = 0

# Display hero statistics
for name, details in heroes.items():

    matches = details["matches"]
    wins = details["wins"]

    win_rate = (wins / matches) * 100

    print(name, details["role"], "win rate",
          round(win_rate, 1), "%")

    if win_rate > best_rate:
        best_rate = win_rate
        best_hero = name

print("Best hero:", best_hero, "(" + str(round(best_rate, 1)) + "%)")

# Update Layla's matches and wins
heroes["Layla"]["matches"] = 41
heroes["Layla"]["wins"] = 27

# Add new hero
heroes["Franco"] = {
    "role": "Tank",
    "matches": 5,
    "wins": 3
}

# Group heroes according to role
role_groups = {}

for name, details in heroes.items():

    role = details["role"]

    role_groups.setdefault(role, []).append(name)

# Display heroes by role
for role, names in role_groups.items():
    print(role + ":", names)

print("Layla now:", heroes["Layla"])
