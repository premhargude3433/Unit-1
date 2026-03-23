import json
import csv

json_file = open("data.json", "r")
data = json.load(json_file)

csv_file = open("output.csv", "w", newline="")
writer = csv.writer(csv_file)

writer.writerow(data[0].keys())

for item in data:
    writer.writerow(item.values())

json_file.close()
csv_file.close()