import customtkinter as ctk
from tkinter import messagebox
from db_connection import connect_db
from visualize_bookings import show_bookings
from insert_data import insert_movies  # to reset movies

# --- Database Helpers ---
def fetch_movies():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, show_time, available_seats, price FROM movies")
    movies = cursor.fetchall()
    conn.close()
    return movies

def book_ticket(movie_id, name, seats):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT available_seats, price FROM movies WHERE id = %s", (movie_id,))
    movie = cursor.fetchone()
    if not movie:
        messagebox.showerror("Error", "Movie not found.")
        return

    available, price = movie
    if seats > available:
        messagebox.showerror("Error", f"Only {available} seats available!")
        return

    total = seats * price
    cursor.execute(
        "INSERT INTO bookings (movie_id, name, seats, total_price) VALUES (%s, %s, %s, %s)",
        (movie_id, name, seats, total)
    )

    cursor.execute(
        "UPDATE movies SET available_seats = available_seats - %s WHERE id = %s",
        (seats, movie_id)
    )

    conn.commit()
    conn.close()
    messagebox.showinfo("Success", f"🎟️ Booking Confirmed!\nTotal: ₹{total}")

# --- Windows ---
def open_booking_window():
    movies = fetch_movies()
    booking_window = ctk.CTkToplevel()
    booking_window.title("🎬 Book Your Movie Ticket")
    booking_window.geometry("700x500")

    title_label = ctk.CTkLabel(booking_window, text="🎬 Movie Ticket Booking", font=("Poppins", 26, "bold"))
    title_label.pack(pady=20)

    movie_var = ctk.StringVar(value="Select Movie")
    movie_list = [f"{m[1]} ({m[2]}) - ₹{m[4]} | {m[3]} seats left" for m in movies]
    movie_dropdown = ctk.CTkOptionMenu(booking_window, values=movie_list, variable=movie_var, width=350)
    movie_dropdown.pack(pady=10)

    name_entry = ctk.CTkEntry(booking_window, placeholder_text="Enter your name", width=300)
    name_entry.pack(pady=10)

    seat_entry = ctk.CTkEntry(booking_window, placeholder_text="Number of seats", width=300)
    seat_entry.pack(pady=10)

    def confirm_booking():
        name = name_entry.get()
        try:
            seats = int(seat_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Please enter valid seat count")
            return

        if not name or movie_var.get() == "Select Movie":
            messagebox.showerror("Error", "Please fill all fields")
            return

        movie_index = movie_list.index(movie_var.get())
        movie_id = movies[movie_index][0]
        book_ticket(movie_id, name, seats)

    ctk.CTkButton(booking_window, text="Confirm Booking ✅", width=250, height=45,
                  font=("Poppins", 18, "bold"), corner_radius=20, command=confirm_booking).pack(pady=25)

# --- Reset Function ---
# --- Reset Function ---
def reset_movies():
    try:
        insert_movies()
        messagebox.showinfo("✅ Reset Successful", "Movies and seats reset successfully!")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to reset: {e}")

# --- Main Dashboard ---
def main_dashboard():
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    root = ctk.CTk()
    root.title("🎥 Movie Booking System")
    root.geometry("800x520")

    title_label = ctk.CTkLabel(root, text="🎥 Movie Ticket Booking System", font=("Poppins", 28, "bold"))
    title_label.pack(pady=25)

    ctk.CTkButton(root, text="🎟️ Book Ticket", width=240, height=50, font=("Poppins", 18, "bold"),
                  corner_radius=20, command=open_booking_window).pack(pady=15)

    ctk.CTkButton(root, text="📋 View All Bookings", width=240, height=50, font=("Poppins", 18, "bold"),
                  corner_radius=20, command=show_bookings).pack(pady=10)

    ctk.CTkButton(root, text="🔄 Reset Movies", width=240, height=50, fg_color="#4444aa", hover_color="#5555ff",
                  font=("Poppins", 18, "bold"), corner_radius=20, command=reset_movies).pack(pady=15)

    ctk.CTkButton(root, text="❌ Exit", width=240, height=50, fg_color="red", hover_color="#ff5555",
                  font=("Poppins", 18, "bold"), corner_radius=20, command=root.destroy).pack(pady=30)

    footer = ctk.CTkLabel(root, text="© 2025 MovieTicket System", font=("Poppins", 12))
    footer.pack(side="bottom", pady=8)

    root.mainloop()

if __name__ == "__main__":
    main_dashboard()
