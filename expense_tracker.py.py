import tkinter as tk
from tkinter import messagebox
import csv
from datetime import datetime
import os

FILE_NAME = "expenses.csv"

# ---------- Create file if not exists ----------
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Category", "Amount", "Description"])


# ---------- Add Expense ----------
def add_expense():
    date = date_entry.get()
    category = category_entry.get()
    amount = amount_entry.get()
    description = desc_entry.get()

    if date == "" or category == "" or amount == "":
        messagebox.showerror("Error", "Please fill required fields")
        return

    try:
        amount = float(amount)
    except ValueError:
        messagebox.showerror("Error", "Amount must be a number")
        return

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

    messagebox.showinfo("Success", "Expense Added")

    date_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)
    desc_entry.delete(0, tk.END)


# ---------- Show All Expenses ----------
def show_expenses():
    top = tk.Toplevel(root)
    top.title("All Expenses")

    text = tk.Text(top, width=70, height=20)
    text.pack()

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            text.insert(tk.END, f"{row}\n")


# ---------- Monthly Report ----------
def monthly_report():
    month = month_entry.get()

    if month == "":
        messagebox.showerror("Error", "Enter month (YYYY-MM)")
        return

    total = 0

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["Date"].startswith(month):
                total += float(row["Amount"])

    messagebox.showinfo("Monthly Report", f"Total Expense for {month}: ₹{total}")


# ---------- GUI ----------
root = tk.Tk()
root.title("Expense Tracker")
root.geometry("400x450")

tk.Label(root, text="Expense Tracker", font=("Arial", 16, "bold")).pack(pady=10)

tk.Label(root, text="Date (YYYY-MM-DD)").pack()
date_entry = tk.Entry(root)
date_entry.pack()

tk.Label(root, text="Category").pack()
category_entry = tk.Entry(root)
category_entry.pack()

tk.Label(root, text="Amount").pack()
amount_entry = tk.Entry(root)
amount_entry.pack()

tk.Label(root, text="Description").pack()
desc_entry = tk.Entry(root)
desc_entry.pack()

tk.Button(root, text="Add Expense", command=add_expense).pack(pady=5)
tk.Button(root, text="Show Expenses", command=show_expenses).pack(pady=5)

tk.Label(root, text="Month (YYYY-MM)").pack()
month_entry = tk.Entry(root)
month_entry.pack()

tk.Button(root, text="Generate Monthly Report", command=monthly_report).pack(pady=10)

root.mainloop()
