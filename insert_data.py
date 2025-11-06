from db_connection import connect_db

def insert_movies():
    conn = connect_db()
    cursor = conn.cursor()

    # Clear old data
    cursor.execute("DELETE FROM bookings")
    cursor.execute("DELETE FROM movies")
    cursor.execute("ALTER TABLE movies AUTO_INCREMENT = 1")

    # Insert fresh data
    movies = [
        ("Avengers: Endgame", "6:00 PM", 100, 250),
        ("Inception", "9:00 PM", 100, 220),
        ("Interstellar", "3:00 PM", 100, 300),
        ("Jawan", "8:00 PM", 100, 180),
        ("Pathaan", "5:00 PM", 100, 200)
    ]

    cursor.executemany(
        "INSERT INTO movies (title, show_time, available_seats, price) VALUES (%s, %s, %s, %s)",
        movies
    )

    conn.commit()  # 🔥 this line is crucial
    conn.close()
    print("✅ Movies inserted successfully!")

if __name__ == "__main__":
    insert_movies()
