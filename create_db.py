import sqlite3

# Connect database
conn = sqlite3.connect("data/travel.db")

cursor = conn.cursor()

# =========================
# PACKAGES TABLE
# =========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS packages (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    name TEXT NOT NULL,

    category TEXT,

    price INTEGER,

    description TEXT
)
""")

# =========================
# BOOKINGS TABLE
# =========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS bookings (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    customer_name TEXT,

    destination TEXT,

    price INTEGER,

    booking_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# =========================
# USERS TABLE
# =========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    name TEXT,

    favorite_destination TEXT
)
""")

# =========================
# SAMPLE PACKAGES
# =========================

packages = [

    ("Bali", "Beach", 500,
     "Beautiful beaches and relaxing resorts."),

    ("Maldives", "Luxury", 800,
     "Luxury island experience with water villas."),

    ("Dubai", "City", 600,
     "Modern city adventures and desert safari."),

    ("Thailand", "Budget", 450,
     "Affordable tropical vacation experience."),

    ("Sri Lanka", "Culture & Nature", 550,
     "Sigiriya, Kandy, Ella, beaches, and wildlife safari."),

    ("Switzerland", "Adventure", 1200,
     "Snow mountains and scenic train journeys."),

    ("Paris", "Romantic", 950,
     "Romantic city of lights and culture.")
]

# Clear old data
cursor.execute("DELETE FROM packages")

# Insert new packages
cursor.executemany("""

INSERT INTO packages (
    name,
    category,
    price,
    description
)

VALUES (?, ?, ?, ?)

""", packages)

conn.commit()

conn.close()

print("Database created successfully!")
