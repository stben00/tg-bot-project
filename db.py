import sqlite3

conn = sqlite3.connect("user.db", check_same_thread=False)
cursor = conn.cursor()
# #check_same_thread отключает проверку потокбезапасности

def create_tables():
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS city (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            city_name TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            city_id INTEGER NOT NULL,
            FOREIGN KEY (city_id) REFERENCES city(id)
        )
    """)
    conn.commit()
def add_cities():

    cities = ["Warsaw", "Krakow", "Gdansk"]
    for city in cities:
        cursor.execute("""
            INSERT INTO city (city_name) VALUES (?)
        """, (city,))
    conn.commit()

def get_cities():
    cursor.execute("""
        SELECT id, city_name FROM city
    """)
    cities = cursor.fetchall()
    for city in cities:
        print(city)

def save_users(name, age, city_id):

    cursor.execute(
        """ INSERT INTO users (name, age, city_id) VALUES (?, ?, ?)
    """, (name, age, city_id))

    conn.commit()

def get_user_with_cities():
    cursor.execute("""
        SELECT users.name, users.age, city.city_name
        FROM users
        JOIN city ON users.city_id = city.id
    """)
    return cursor.fetchall()

create_tables()
add_cities()

get_cities()

save_users("Bekzat", 20, 1)
save_users("Ali", 22, 2)
save_users("Omar", 19, 3)

get_user_with_cities()

conn.close()

