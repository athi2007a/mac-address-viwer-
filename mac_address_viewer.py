import tkinter as tk
from tkinter import ttk, messagebox
import psutil


def get_interfaces():
    """Return list of (interface_name, mac_address, status)."""
    interfaces = []
    stats = psutil.net_if_stats()
    addrs = psutil.net_if_addrs()

    for name, addr_list in addrs.items():
        mac = "N/A"
        for addr in addr_list:
            if addr.family == psutil.AF_LINK:
                mac = addr.address.upper()
                break

        if not mac or mac == "N/A":
            continue

        status = "Active" if (name in stats and stats[name].isup) else "Inactive"
        interfaces.append((name, mac, status))

    return interfaces


def refresh():
    """Reload all interfaces into the listbox."""
    interface_listbox.delete(0, tk.END)
    mac_var.set("Select an interface to view its MAC address.")
    status_var.set("")
    details.clear()

    for name, mac, status in get_interfaces():
        interface_listbox.insert(tk.END, name)
        details[name] = (mac, status)

    status_bar.config(text="Refreshed successfully.", fg="#27ae60")


def on_select(event):
    """Show MAC address and status when an interface is selected."""
    selection = interface_listbox.curselection()
    if not selection:
        return

    name = interface_listbox.get(selection[0])
    mac, status = details.get(name, ("N/A", "Unknown"))

    mac_var.set(mac)
    status_var.set(status)

    # Color status text
    status_value_label.config(fg="#27ae60" if status == "Active" else "#e74c3c")
    status_bar.config(text=f"Showing: {name}", fg="#2c3e50")


def copy_mac():
    """Copy the currently displayed MAC address to clipboard."""
    mac = mac_var.get()
    if not mac or mac.startswith("Select"):
        messagebox.showwarning("Nothing to Copy", "Please select an interface first.")
        return
    root.clipboard_clear()
    root.clipboard_append(mac)
    root.update()
    status_bar.config(text=f"Copied: {mac}", fg="#2980b9")


# ── Main Window ───────────────────────────────────────────────────────────────
root = tk.Tk()
root.title("MAC Address Viewer")
root.geometry("560x460")
root.resizable(False, False)
root.configure(bg="#f0f4f8")

details = {}  # name -> (mac, status)

# ── Title Bar ─────────────────────────────────────────────────────────────────
tk.Label(
    root, text="MAC Address Viewer",
    font=("Helvetica", 17, "bold"),
    bg="#2c3e50", fg="white", pady=10
).pack(fill=tk.X)

# ── Main Content ──────────────────────────────────────────────────────────────
content = tk.Frame(root, bg="#f0f4f8")
content.pack(fill=tk.BOTH, expand=True, padx=24, pady=12)

# ── Left: Interface List ───────────────────────────────────────────────────────
left = tk.Frame(content, bg="#f0f4f8")
left.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 16))

tk.Label(left, text="Network Interfaces",
         font=("Helvetica", 11, "bold"),
         bg="#f0f4f8", fg="#2c3e50").pack(anchor=tk.W)

listbox_frame = tk.Frame(left, bg="#f0f4f8")
listbox_frame.pack(fill=tk.Y, expand=True)

scrollbar = tk.Scrollbar(listbox_frame, orient=tk.VERTICAL)
interface_listbox = tk.Listbox(
    listbox_frame, yscrollcommand=scrollbar.set,
    font=("Courier", 11), width=22, height=12,
    selectbackground="#3498db", selectforeground="white",
    bg="white", relief=tk.FLAT, bd=1,
    highlightthickness=1, highlightcolor="#3498db"
)
scrollbar.config(command=interface_listbox.yview)
interface_listbox.pack(side=tk.LEFT, fill=tk.Y)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

interface_listbox.bind("<<ListboxSelect>>", on_select)

# ── Right: MAC Details ─────────────────────────────────────────────────────────
right = tk.Frame(content, bg="#f0f4f8")
right.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

tk.Label(right, text="MAC Address Details",
         font=("Helvetica", 11, "bold"),
         bg="#f0f4f8", fg="#2c3e50").pack(anchor=tk.W)

detail_box = tk.Frame(right, bg="white", bd=1, relief=tk.SOLID, padx=14, pady=14)
detail_box.pack(fill=tk.BOTH, expand=True)

# MAC Address row
tk.Label(detail_box, text="MAC Address:",
         font=("Helvetica", 10, "bold"),
         bg="white", fg="#636e72").grid(row=0, column=0, sticky=tk.W, pady=4)

mac_var = tk.StringVar(value="Select an interface to view its MAC address.")
tk.Label(detail_box, textvariable=mac_var,
         font=("Courier", 12, "bold"),
         bg="white", fg="#2c3e50",
         wraplength=240, justify=tk.LEFT).grid(row=1, column=0, sticky=tk.W, pady=(0, 12))

# Status row
tk.Label(detail_box, text="Status:",
         font=("Helvetica", 10, "bold"),
         bg="white", fg="#636e72").grid(row=2, column=0, sticky=tk.W, pady=4)

status_var = tk.StringVar()
status_value_label = tk.Label(detail_box, textvariable=status_var,
                               font=("Helvetica", 12, "bold"),
                               bg="white")
status_value_label.grid(row=3, column=0, sticky=tk.W)

# ── Buttons ───────────────────────────────────────────────────────────────────
btn_frame = tk.Frame(root, bg="#f0f4f8")
btn_frame.pack(pady=8)

btn_style = dict(font=("Helvetica", 10), relief=tk.FLAT, padx=14, pady=5, cursor="hand2", fg="white")

tk.Button(btn_frame, text="Copy MAC",  bg="#3498db", command=copy_mac,  **btn_style).grid(row=0, column=0, padx=8)
tk.Button(btn_frame, text="Refresh",   bg="#2ecc71", command=refresh,   **btn_style).grid(row=0, column=1, padx=8)
tk.Button(btn_frame, text="Exit",      bg="#e74c3c", command=root.quit, **btn_style).grid(row=0, column=2, padx=8)

# ── Status Bar ────────────────────────────────────────────────────────────────
status_bar = tk.Label(
    root, text="Ready", font=("Helvetica", 9),
    bg="#dfe6e9", fg="#636e72", anchor=tk.W, padx=10, pady=3
)
status_bar.pack(fill=tk.X, side=tk.BOTTOM)

# ── Initial Load ──────────────────────────────────────────────────────────────
refresh()

root.mainloop()
