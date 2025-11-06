import pandas as pd
from db_connection import connect_db


def export_to_csv():
    conn = connect_db()

    # Export Movies
    movies = pd.read_sql("SELECT * FROM movies", conn)
    movies.to_csv("movies.csv", index=False)

    # Export Bookings
    bookings = pd.read_sql("""
        SELECT b.id AS booking_id, m.title AS movie_title, 
               b.name AS customer_name, b.seats, 
               b.total_price, b.booking_time
        FROM bookings b 
        JOIN movies m ON b.movie_id = m.id
    """, conn)
    bookings.to_csv("bookings.csv", index=False)

    conn.close()
    print("✅ Exported: movies.csv and bookings.csv")


if __name__ == "__main__":
    export_to_csv()
