import tkinter as tk
from tkinter import messagebox
import datetime
import os

MENU = {
    "Burger": 5.99,
    "Pizza": 8.50,
    "Fries": 2.99,
    "Salad": 4.25,
    "Soda": 1.50,
}

class FoodOrderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Food Order")
        self.vars = {}
        self.create_widgets()

    def create_widgets(self):
        frame = tk.Frame(self.root, padx=10, pady=10)
        frame.pack(fill="both", expand=True)

        tk.Label(frame, text="Customer Name:").grid(row=0, column=0, sticky="w")
        self.name_entry = tk.Entry(frame, width=30)
        self.name_entry.grid(row=0, column=1, columnspan=2, sticky="w")

        tk.Label(frame, text="Phone:").grid(row=1, column=0, sticky="w")
        self.phone_entry = tk.Entry(frame, width=20)
        self.phone_entry.grid(row=1, column=1, sticky="w")

        tk.Label(frame, text="Address:").grid(row=2, column=0, sticky="nw")
        self.address_text = tk.Text(frame, width=30, height=3)
        self.address_text.grid(row=2, column=1, columnspan=2, sticky="w")

        tk.Label(frame, text="Menu:").grid(row=3, column=0, sticky="w", pady=(8,0))
        menu_frame = tk.Frame(frame)
        menu_frame.grid(row=4, column=0, columnspan=3, sticky="w")

        for i, (item, price) in enumerate(MENU.items()):
            tk.Label(menu_frame, text=f"{item} (${price:.2f})").grid(row=i, column=0, sticky="w", padx=(0,8))
            var = tk.IntVar(value=0)
            self.vars[item] = var
            spin = tk.Spinbox(menu_frame, from_=0, to=20, width=5, textvariable=var)
            spin.grid(row=i, column=1, sticky="w")

        btn_frame = tk.Frame(frame, pady=10)
        btn_frame.grid(row=5, column=0, columnspan=3)

        tk.Button(btn_frame, text="Place Order", command=self.place_order).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Clear", command=self.clear_form).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Quit", command=self.root.quit).grid(row=0, column=2, padx=5)

        self.status_label = tk.Label(frame, text="", fg="green")
        self.status_label.grid(row=6, column=0, columnspan=3, sticky="w")

    def place_order(self):
        name = self.name_entry.get().strip()
        phone = self.phone_entry.get().strip()
        address = self.address_text.get("1.0", "end").strip()

        items = []
        total = 0.0
        for item, var in self.vars.items():
            qty = var.get()
            if qty > 0:
                price = MENU[item]
                subtotal = qty * price
                items.append((item, qty, price, subtotal))
                total += subtotal

        if not name:
            messagebox.showwarning("Missing info", "Please enter customer name.")
            return
        if not items:
            messagebox.showwarning("No items", "Please select at least one item.")
            return

        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        order_lines = [
            f"Order Time: {timestamp}",
            f"Customer: {name}",
            f"Phone: {phone}",
            f"Address: {address}",
            "Items:"
        ]
        for item, qty, price, subtotal in items:
            order_lines.append(f"  {qty} x {item} @ ${price:.2f} = ${subtotal:.2f}")
        order_lines.append(f"Total: ${total:.2f}")
        order_lines.append("-" * 40)

        try:
            os.makedirs(os.path.dirname("orders.txt") or ".", exist_ok=True)
            with open("orders.txt", "a", encoding="utf-8") as f:
                f.write("\n".join(order_lines) + "\n")
        except Exception as e:
            messagebox.showerror("Save Error", f"Failed to save order: {e}")
            return

        self.status_label.config(text="Order saved to orders.txt")
        messagebox.showinfo("Order Placed", f"Order placed successfully.\nTotal: ${total:.2f}")
        self.clear_form()

    def clear_form(self):
        self.name_entry.delete(0, "end")
        self.phone_entry.delete(0, "end")
        self.address_text.delete("1.0", "end")
        for var in self.vars.values():
            var.set(0)
        self.status_label.config(text="")

if __name__ == "__main__":
    root = tk.Tk()
    app = FoodOrderApp(root)
    root.mainloop()