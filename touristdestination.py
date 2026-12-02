
group_a = {"Kathmandu", "Pokhara", "Chitwan", "Lumbini"}

group_b = {"Kathmandu", "Pokhara", "Everest Base Camp", "Bandipur"}

group_c = {"Pokhara", "Rara Lake", "Lumbini"}

# Places visited by A or B
a_or_b = group_a | group_b

# Places visited by both A and B
both = group_a & group_b

# Places visited only by A
only_a = group_a - group_b

# Places visited by A or B but not both
different = group_a ^ group_b

# Places visited by all three groups
all_three = group_a & group_b & group_c

print("A or B:", ", ".join(sorted(a_or_b)))
print("Both A and B:", ", ".join(sorted(both)))
print("Only A:", ", ".join(sorted(only_a)))
print("A or B, not both:", ", ".join(sorted(different)))
print("All three groups:", ", ".join(sorted(all_three)))

# Add Bandipur to group C
group_c.add("Bandipur")

# Check membership
print("Has group C visited Bandipur?", "Bandipur" in group_c)

# Count unique places
all_places = group_a | group_b | group_c

print("Unique places:", len(all_places))
