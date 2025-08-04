import tkinter as tk
from gui import admin_window, audit_window
import traceback
from tkinter import messagebox

def safe_call(fn):
    def wrapped():
        try:
            fn()
        except Exception as e:
            messagebox.showerror("Erreur", str(e))
            traceback.print_exc()
    return wrapped

def launch_main_window():
    root = tk.Tk()
    root.title("SysAdmin Control Center")
    root.geometry("350x250")

    tk.Label(root, text="Bienvenue dans SysAdmin Control Center", font=("Arial", 14)).pack(pady=20)

    tk.Button(root,
              text="🔐 Administration AD",
              width=30,
              command=safe_call(admin_window.open_window)
    ).pack(pady=5)

    tk.Button(root,
              text="🔍 Audit machine",
              width=30,
              command=safe_call(audit_window.open_window)
    ).pack(pady=5)

    tk.Button(root, text="Quitter", width=30, command=root.quit).pack(pady=20)

    root.mainloop()
