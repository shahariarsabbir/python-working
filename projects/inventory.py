import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

FILE_NAME = "inventory.json"


class InventoryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Inventory Management System")
        self.root.geometry("850x500")

        self.inventory = []

        self.create_widgets()
        self.load_inventory()

    def create_widgets(self):
        frame = tk.Frame(self.root)
        frame.pack(fill="x", padx=10, pady=10)

        tk.Label(frame, text="Item Name").grid(row=0, column=0)
        self.name_entry = tk.Entry(frame)
        self.name_entry.grid(row=0, column=1)

        tk.Label(frame, text="Quantity").grid(row=0, column=2)
        self.qty_entry = tk.Entry(frame)
        self.qty_entry.grid(row=0, column=3)

        tk.Label(frame, text="Price").grid(row=0, column=4)
        self.price_entry = tk.Entry(frame)
        self.price_entry.grid(row=0, column=5)

        tk.Button(frame, text="Add Item", command=self.add_item).grid(row=1, column=0, pady=10)

        tk.Button(frame, text="Update Item", command=self.update_item).grid(row=1, column=1)

        tk.Button(frame, text="Delete Item", command=self.delete_item).grid(row=1, column=2)

        tk.Button(frame, text="Clear", command=self.clear_entries).grid(row=1, column=3)

        tk.Label(frame, text="Search").grid(row=1, column=4)
        self.search_entry = tk.Entry(frame)
        self.search_entry.grid(row=1, column=5)

        tk.Button(frame, text="Search", command=self.search_item).grid(row=1, column=6)

        columns = ("Name", "Quantity", "Price", "Total")

        self.tree = ttk.Treeview(self.root, columns=columns, show="headings")

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=180)

        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

        self.tree.bind("<<TreeviewSelect>>", self.select_item)

    def add_item(self):
        name = self.name_entry.get().strip()

        if not name:
            messagebox.showerror("Error", "Item name required")
            return

        try:
            qty = int(self.qty_entry.get())
            price = float(self.price_entry.get())
        except:
            messagebox.showerror("Error", "Invalid quantity or price")
            return

        total = qty * price

        self.inventory.append({
            "name": name,
            "qty": qty,
            "price": price,
            "total": total
        })

        self.refresh_tree()
        self.save_inventory()
        self.clear_entries()

    def update_item(self):
        selected = self.tree.selection()

        if not selected:
            return

        index = self.tree.index(selected)

        try:
            qty = int(self.qty_entry.get())
            price = float(self.price_entry.get())
        except:
            return

        self.inventory[index] = {
            "name": self.name_entry.get(),
            "qty": qty,
            "price": price,
            "total": qty * price
        }

        self.refresh_tree()
        self.save_inventory()

    def delete_item(self):
        selected = self.tree.selection()

        if not selected:
            return

        index = self.tree.index(selected)

        del self.inventory[index]

        self.refresh_tree()
        self.save_inventory()
        self.clear_entries()

    def select_item(self, event):
        selected = self.tree.selection()

        if not selected:
            return

        values = self.tree.item(selected[0])["values"]

        self.name_entry.delete(0, tk.END)
        self.qty_entry.delete(0, tk.END)
        self.price_entry.delete(0, tk.END)

        self.name_entry.insert(0, values[0])
        self.qty_entry.insert(0, values[1])
        self.price_entry.insert(0, values[2])

    def search_item(self):
        keyword = self.search_entry.get().lower()

        for row in self.tree.get_children():
            self.tree.delete(row)

        for item in self.inventory:
            if keyword in item["name"].lower():
                self.tree.insert("", tk.END, values=(
                    item["name"],
                    item["qty"],
                    f"{item['price']:.2f}",
                    f"{item['total']:.2f}"
                ))

    def refresh_tree(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        for item in self.inventory:
            self.tree.insert("", tk.END, values=(
                item["name"],
                item["qty"],
                f"{item['price']:.2f}",
                f"{item['total']:.2f}"
            ))

    def clear_entries(self):
        self.name_entry.delete(0, tk.END)
        self.qty_entry.delete(0, tk.END)
        self.price_entry.delete(0, tk.END)

    def save_inventory(self):
        with open(FILE_NAME, "w") as f:
            json.dump(self.inventory, f, indent=4)

    def load_inventory(self):
        if os.path.exists(FILE_NAME):
            with open(FILE_NAME, "r") as f:
                self.inventory = json.load(f)
            self.refresh_tree()


root = tk.Tk()
app = InventoryApp(root)
root.mainloop()