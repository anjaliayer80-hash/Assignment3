
water_level = 17.2
rise = 0.3

warning_level = 20
danger_level = 24

hour = 0
warning_sent = False

while water_level < danger_level:

    hour = hour + 1

    water_level = water_level + rise

    print("Hour", hour, ":", round(water_level, 1), "m")

    if water_level >= warning_level and warning_sent == False:
        print("WARNING: level crossed 20.0 m - alert villages")
        warning_sent = True

    rise = rise + 0.2

    if hour == 48:
        print("Stopped after 48 hours")
        break

if water_level >= danger_level:
    print("DANGER level reached after", hour, "hours - EVACUATE")
