import tkinter as tk
from tkinter import messagebox

# ---------------- STOCK DATA ----------------
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 2800,
    "AMZN": 3300,
    "MSFT": 300
}

portfolio = {}

# ---------------- FUNCTIONS ----------------
def add_stock():
    name = stock_entry.get().upper()
    qty = quantity_entry.get()

    if name not in stock_prices:
        messagebox.showerror("Error", "Stock not found!")
        return

    if not qty.isdigit():
        messagebox.showerror("Error", "Enter valid quantity!")
        return

    qty = int(qty)

    if name in portfolio:
        portfolio[name] += qty
    else:
        portfolio[name] = qty

    update_display()
    stock_entry.delete(0, tk.END)
    quantity_entry.delete(0, tk.END)


def update_display():
    display_text.delete("1.0", tk.END)
    total = 0

    for stock, qty in portfolio.items():
        price = stock_prices[stock]
        value = price * qty
        total += value
        display_text.insert(tk.END, f"{stock} - Qty: {qty} - Value: ${value}\n")

    total_label.config(text=f"Total Investment: ${total}")


def save_to_file():
    with open("portfolio.txt", "w") as f:
        total = 0
        for stock, qty in portfolio.items():
            price = stock_prices[stock]
            value = price * qty
            total += value
            f.write(f"{stock} - Qty: {qty} - Value: ${value}\n")

        f.write(f"\nTotal Investment: ${total}")

    messagebox.showinfo("Saved", "Portfolio saved to portfolio.txt")


def reset():
    portfolio.clear()
    display_text.delete("1.0", tk.END)
    total_label.config(text="Total Investment: $0")


# ---------------- UI ----------------
root = tk.Tk()
root.title("Stock Portfolio Tracker 📊")
root.geometry("500x500")
root.config(bg="#1e1e2f")

title = tk.Label(root, text="Stock Tracker", font=("Arial", 20, "bold"), bg="#1e1e2f", fg="white")
title.pack(pady=10)

frame = tk.Frame(root, bg="#1e1e2f")
frame.pack()

tk.Label(frame, text="Stock Name:", bg="#1e1e2f", fg="white").grid(row=0, column=0)
stock_entry = tk.Entry(frame)
stock_entry.grid(row=0, column=1)

tk.Label(frame, text="Quantity:", bg="#1e1e2f", fg="white").grid(row=1, column=0)
quantity_entry = tk.Entry(frame)
quantity_entry.grid(row=1, column=1)

add_btn = tk.Button(root, text="Add Stock", command=add_stock, bg="#4CAF50", fg="white")
add_btn.pack(pady=10)

display_text = tk.Text(root, height=10, width=50)
display_text.pack()

total_label = tk.Label(root, text="Total Investment: $0", font=("Arial", 14), bg="#1e1e2f", fg="yellow")
total_label.pack(pady=10)

save_btn = tk.Button(root, text="Save to File", command=save_to_file, bg="#2196F3", fg="white")
save_btn.pack(pady=5)

reset_btn = tk.Button(root, text="Reset", command=reset, bg="#FF5722", fg="white")
reset_btn.pack(pady=5)

root.mainloop()