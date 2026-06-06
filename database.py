import sqlite3

DB_PATH = "data/travel.db"


def connect():

    return sqlite3.connect(DB_PATH)


# =========================
# GET ALL PACKAGES
# =========================

def get_all_packages():

    conn = connect()

    cursor = conn.cursor()

    cursor.execute("""

    SELECT name, category, price

    FROM packages

    """)

    results = cursor.fetchall()

    conn.close()

    return results


# =========================
# GET PACKAGE BY NAME
# =========================

def get_package_by_name(name):

    conn = connect()

    cursor = conn.cursor()

    cursor.execute("""

    SELECT name, category, price, description

    FROM packages

    WHERE LOWER(name) LIKE LOWER(?)

    """, ('%' + name + '%',))

    result = cursor.fetchone()

    conn.close()

    return result


# =========================
# GET ALL DESTINATIONS
# =========================

def get_all_destinations():

    conn = connect()

    cursor = conn.cursor()

    cursor.execute("""

    SELECT name

    FROM packages

    """)

    results = cursor.fetchall()

    conn.close()

    return [r[0] for r in results]


# =========================
# SAVE BOOKING
# =========================

def save_booking(customer_name, destination, price):

    conn = connect()

    cursor = conn.cursor()

    cursor.execute("""

    INSERT INTO bookings (
        customer_name,
        destination,
        price
    )

    VALUES (?, ?, ?)

    """, (customer_name, destination, price))

    conn.commit()

    conn.close()


# =========================
# GET BOOKINGS
# =========================

def get_bookings(customer_name):

    conn = connect()

    cursor = conn.cursor()

    cursor.execute("""

    SELECT destination, price, booking_date

    FROM bookings

    WHERE customer_name LIKE ?

    """, ('%' + customer_name + '%',))

    results = cursor.fetchall()

    conn.close()

    return results


# =========================
# CANCEL BOOKING
# =========================

def cancel_booking(customer_name, destination):

    conn = connect()

    cursor = conn.cursor()

    cursor.execute("""

    DELETE FROM bookings

    WHERE customer_name = ?
    AND destination = ?

    """, (customer_name, destination))

    conn.commit()

    conn.close()


# =========================
# RECOMMEND PACKAGES
# =========================

def recommend_packages(category=None, max_price=None):

    conn = connect()

    cursor = conn.cursor()

    query = """

    SELECT name, category, price

    FROM packages

    WHERE 1=1

    """

    params = []

    if category:

        query += " AND category LIKE ?"

        params.append('%' + category + '%')

    if max_price:

        query += " AND price <= ?"

        params.append(max_price)

    cursor.execute(query, params)

    results = cursor.fetchall()

    conn.close()

    return results