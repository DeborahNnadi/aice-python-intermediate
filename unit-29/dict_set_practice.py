#Map stations and signal strength

stations = ["Multinet", "Globacom", "Airtel", "NTA", "Startimes"]
signal_strength = [78, 67, 89, 90, 55]
signal_strength_map = {station: signal_strength for station, signal_strength in zip(stations, signal_strength)}

#Set comprehension
cities_with_dupes = ["Owerri", "Kano", "Port Harcourt", "Owerri", "Dutse", "Kano", "Owerri"]
first_letters = {city [0] for city in cities_with_dupes}

print(signal_strength_map)
print(first_letters)

