import tkinter as tk

root = tk.Tk()
root.title("Grocery List")
root.geometry("400x400")
root.resizable(False, False)

item_label = tk.Label(root, text="Item Name:")
item_label.pack()
item_entry = tk.Entry(root)
item_entry.pack()

qty_label = tk.Label(root, text="Quantity:")
qty_label.pack()
qty_entry = tk.Entry(root)
qty_entry.pack()

listbox = tk.Listbox(root, width=40)
listbox.pack()

def show_error(msg):
    err = tk.Toplevel(root)
    err.title("Error")
    err.geometry("200x100")
    tk.Label(err, text=msg).pack()
    tk.Button(err, text="Close", command=err.destroy).pack()

def add_item():
    item = item_entry.get()
    qty = qty_entry.get()
    if item == "" or qty == "":
        show_error("Missing item or qty")
    else:
        listbox.insert(tk.END, item + " - " + qty)
    item_entry.delete(0, tk.END)
    qty_entry.delete(0, tk.END)

def delete_item():
    try:
        index = listbox.curselection()[0]
        listbox.delete(index)
    except:
        show_error("Nothing selected")

tk.Button(root, text="Add Item", command=add_item).pack()
tk.Button(root, text="Delete Item", command=delete_item).pack()
          
root.mainloop()