import tkinter as tk
from tkinter import messagebox, Menu
import csv
import os
import subprocess
# File name
CSV_FILE = "contacts.csv"

# Ensure CSV exists with headers
def initialize_csv():
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Full Name", "Email Address", "Phone Number", "Address"])

# Function to submit data
def submit():
    name = entry_name.get().strip()
    email = entry_email.get().strip()
    phone = entry_phone.get().strip()
    address = entry_address.get("1.0", tk.END).strip()

    # Validation
    if not name or not email or not phone or not address:
        messagebox.showwarning("Input Error", "All fields must be filled!")
        return

    # Save to CSV
    with open(CSV_FILE, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, email, phone, address])

    messagebox.showinfo("Success", "Contact saved successfully!")

    clear()

# Function to clear fields
def clear():
    entry_name.delete(0, tk.END)
    entry_email.delete(0, tk.END)
    entry_phone.delete(0, tk.END)
    entry_address.delete("1.0", tk.END)

# Function to view CSV file
def view_contacts():
    if os.path.exists(CSV_FILE):
        try:
            if os.name == "nt":  # Windows
                os.startfile(CSV_FILE)
            elif os.name == "posix":  # macOS/Linux
                subprocess.call(["open", CSV_FILE]) if sys.platform == "darwin" else subprocess.call(["xdg-open", CSV_FILE])
        except Exception as e:
            messagebox.showerror("Error", f"Unable to open file: {e}")
    else:
        messagebox.showinfo("No File", "No contacts have been saved yet.")

# Initialize CSV
initialize_csv()

# Tkinter window setup
root = tk.Tk()
root.title("Contact Form")
root.geometry("400x400")
root.config(bg="#f0f8ff")

# Labels & Input fields
tk.Label(root, text="Full Name:", bg="#f0f8ff").pack(pady=5)
entry_name = tk.Entry(root, width=40)
entry_name.pack(pady=5)

tk.Label(root, text="Email Address:", bg="#f0f8ff").pack(pady=5)
entry_email = tk.Entry(root, width=40)
entry_email.pack(pady=5)

tk.Label(root, text="Phone Number:", bg="#f0f8ff").pack(pady=5)
entry_phone = tk.Entry(root, width=40)
entry_phone.pack(pady=5)

tk.Label(root, text="Address:", bg="#f0f8ff").pack(pady=5)
entry_address = tk.Text(root, width=30, height=4)
entry_address.pack(pady=5)

# Buttons
tk.Button(root, text="Submit", command=submit, bg="lightgreen").pack(pady=10)
tk.Button(root, text="Clear", command=clear, bg="lightcoral").pack(pady=5)

# Menu Bar
menu_bar = Menu(root)
root.config(menu=menu_bar)

file_menu = Menu(menu_bar, tearoff=0)
menu_bar.add_cascade(label="File", menu=file_menu)
file_menu.add_command(label="View Contacts", command=view_contacts)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.quit)

# Run application
root.mainloop()