import tkinter as tk
from tkinter import ttk, messagebox
import requests


# -----------------------------
#   Currency Converter Logic
# -----------------------------
def convert_currency():
    try:
        amount = float(amount_entry.get())
        from_curr = from_combo.get()
        to_curr = to_combo.get()

        if not from_curr or not to_curr:
            messagebox.showwarning("Missing Data", "Please select both currencies.")
            return

        url = f"https://api.exchangerate.host/convert?from={from_curr}&to={to_curr}&amount={amount}"
        response = requests.get(url).json()

        if response.get("result") is None:
            messagebox.showerror("Error", "Conversion failed. Try again.")
            return

        result = response["result"]
        result_label.config(text=f"{amount} {from_curr} = {result:.4f} {to_curr}")

    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number for amount.")
    except Exception as e:
        messagebox.showerror("Error", f"Unexpected error: {e}")


# -----------------------------
#       GUI Setup
# -----------------------------
root = tk.Tk()
root.title("Currency Converter")
root.geometry("420x300")
root.resizable(False, False)

root.configure(bg="#1e1e1e")

title_label = tk.Label(
    root, text="Currency Converter", font=("Arial", 18, "bold"), fg="#00e5ff", bg="#1e1e1e"
)
title_label.pack(pady=10)

frame = tk.Frame(root, bg="#1e1e1e")
frame.pack(pady=10)

# Amount Entry
tk.Label(frame, text="Amount:", font=("Arial", 12), fg="white", bg="#1e1e1e").grid(row=0, column=0, padx=5, pady=5)
amount_entry = tk.Entry(frame, font=("Arial", 12), width=12)
amount_entry.grid(row=0, column=1, padx=5, pady=5)

# Currency Dropdowns
currencies = ["USD", "EUR", "GBP", "EGP", "SAR", "AED", "JPY", "CNY"]

tk.Label(frame, text="From:", font=("Arial", 12), fg="white", bg="#1e1e1e").grid(row=1, column=0, padx=5, pady=5)
from_combo = ttk.Combobox(frame, values=currencies, font=("Arial", 12), width=10)
from_combo.grid(row=1, column=1, padx=5, pady=5)
from_combo.current(0)

tk.Label(frame, text="To:", font=("Arial", 12), fg="white", bg="#1e1e1e").grid(row=2, column=0, padx=5, pady=5)
to_combo = ttk.Combobox(frame, values=currencies, font=("Arial", 12), width=10)
to_combo.grid(row=2, column=1, padx=5, pady=5)
to_combo.current(1)

# Convert Button
convert_button = tk.Button(
    root,
    text="Convert",
    font=("Arial", 14, "bold"),
    bg="#00bcd4",
    fg="black",
    width=12,
    command=convert_currency,
)
convert_button.pack(pady=10)

# Result Label
result_label = tk.Label(
    root, text="", font=("Arial", 14, "bold"), fg="#00ff88", bg="#1e1e1e"
)
result_label.pack(pady=10)

root.mainloop()

