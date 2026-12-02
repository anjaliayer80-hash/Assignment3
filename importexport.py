
trade = [
    ("Carpet", "USA", "export", 12.5),
    ("Petroleum", "India", "import", 210.0),
    ("Tea", "India", "export", 8.2),
    ("Pashmina", "UK", "export", 6.1),
    ("Vehicles", "Japan", "import", 45.3),
    ("Cardamom", "India", "export", 9.7)
]

# 1. Calculate total exports and imports
total_exports = 0
total_imports = 0

for product, country, kind, value in trade:
    if kind == "export":
        total_exports += value
    else:
        total_imports += value

trade_balance = total_exports - total_imports

print("Total Exports:", total_exports)
print("Total Imports:", total_imports)
print("Trade Balance:", trade_balance)


# 2. Find the top export product
exports = []

for product, country, kind, value in trade:
    if kind == "export":
        exports.append((product, value))

top_export = max(exports, key=lambda x: x[1])

print("Top Export Product:", top_export[0])
print("Export Value:", top_export[1])


# 3. Collect trading partners in a set and print sorted
countries = set()

for product, country, kind, value in trade:
    countries.add(country)

print("Trading Partners:", sorted(countries))


# 4. Print first record and its product
print("First Record:", trade[0])
print("First Product:", trade[0][0])

# Count deals with India
india_count = 0

for product, country, kind, value in trade:
    if country == "India":
        india_count += 1

print("Deals with India:", india_count)



