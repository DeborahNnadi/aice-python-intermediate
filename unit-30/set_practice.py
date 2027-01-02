#Create a set
countries = {"Nigeria", "Dakar", "Guinea", "Ghana", "Egypt"}
print(countries)

#Add to set
countries.add("Liberia")
print(f"After Add: {countries}")

#Remove or discard
countries.remove("Dakar")
print(f"After remove: {countries}")

print("Nigeria" in countries)
print("Nairobi" in countries)

