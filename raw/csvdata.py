import csv

with open("students.csv","w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Name", "Score"])
    writer.writerow(["Grace", 85])
    writer.writerow(["James", 90])
    writer.writerow(["Lily", 95])