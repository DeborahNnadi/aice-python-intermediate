#Read from source file
with open("information.txt", "r") as file:
    raw_data = file.readlines()

#clean and process in memory
processed = []
for i, data in enumerate(raw_data, 1):
    clean = data.strip()
    if clean:
        processed.append(f"{i:02d}. {clean}")

#write the formatted output to a new file
with open("new_information.txt", "w") as file:
    file.write("ADDITIONAL INFORMATION\n")
    file.write("=" * 30 + "\n")
    for entry in processed:
        file.write(entry + "\n")

print(f"Report Written: {len(processed)} information processed")


