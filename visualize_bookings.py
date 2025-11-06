import customtkinter as ctk
from tkinter import ttk
from db_connection import connect_db

def load_bookings():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT b.id, m.title, b.name, b.seats, b.total_price, b.booking_time 
        FROM bookings b 
        JOIN movies m ON b.movie_id = m.id
        ORDER BY b.booking_time DESC
    """)
    data = cursor.fetchall()
    conn.close()
    return data

def show_bookings():
    data = load_bookings()

    bookings_window = ctk.CTkToplevel()
    bookings_window.title("📋 All Movie Bookings")
    bookings_window.geometry("800x500")

    title_label = ctk.CTkLabel(bookings_window, text="📋 All Movie Bookings", font=("Poppins", 22, "bold"))
    title_label.pack(pady=20)

    frame = ctk.CTkFrame(bookings_window, corner_radius=10)
    frame.pack(padx=20, pady=10, fill="both", expand=True)

    columns = ("ID", "Movie", "Name", "Seats", "Price", "Booked At")
    table = ttk.Treeview(frame, columns=columns, show="headings", height=15)

    for col in columns:
        table.heading(col, text=col)
        table.column(col, anchor="center", width=120)

    table.pack(fill="both", expand=True, padx=10, pady=10)

    for row in data:
        table.insert("", "end", values=row)

    bookings_window.mainloop()
