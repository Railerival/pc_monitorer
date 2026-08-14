import psutil

battery = psutil.sensors_battery()
battery_percent = int(battery.percent)
power_plugged = battery.power_plugged

# print(battery_percent)
# print(power_plugged)