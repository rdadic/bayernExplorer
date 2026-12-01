import csv
import sqlite3

connection = sqlite3.connect("db.sqlite3")
cursor = connection.cursor()

query = """
    INSERT INTO destinations_destination
    (name, slug, category, address, region, latitude, longitude, description, image)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
"""

values = []

with open("destinations.csv", "r", encoding="utf-8-sig") as file:

    reader = csv.DictReader(file, delimiter=",")

    for row in reader: 

        values.append((
            row["name"],
            row["slug"],
            row["category"],
            row["address"],
            row["region"],
            float(row["latitude"]) if row["latitude"] else None,
            float(row["longitude"]) if row["longitude"] else None, 
            row["description"],
            ""
        ))

cursor.executemany(query, values)

connection.commit()
connection.close()

print(f"{len(values)} destinations importe successfully!")


    