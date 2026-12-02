import sqlite3

# Connect to SQLite database
connection = sqlite3.connect("ecosort.db")

# Fetch all database tables
cursor = connection.cursor()

cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = ?
    ORDER BY name
""", ("table",))

tables = cursor.fetchall()

print("\n===== ECOSORT AI DATABASE TABLES =====")

for table in tables:
    print("✅", table[0])

print("======================================")
print("Total tables:", len(tables))

connection.close()