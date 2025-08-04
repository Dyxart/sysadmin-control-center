import tkinter as tk
from tkinter import simpledialog, messagebox
from core.ad_utils import auth_ad, list_users
from core.bitlocker_utils import bitlocker_status
from core.laps_utils import get_laps_password
import socket

def open_window():
    login = simpledialog.askstring("Connexion AD", "DOMAINE\\Utilisateur :")
    if not login:
        return
    password = simpledialog.askstring("Mot de passe AD", "Mot de passe :", show="*")
    if password is None:
        return

    if not auth_ad(login, password):
        messagebox.showerror("Échec", "Connexion AD impossible.")
        return

    win = tk.Toplevel()
    win.title("Outils AD")
    win.geometry("300x200")

    tk.Button(win, text="👤 Gérer les utilisateurs",
              width=25, command=manage_users).pack(pady=10)
    tk.Button(win, text="💻 Gérer les ordinateurs",
              width=25, command=manage_computers).pack(pady=10)

def manage_users():
    users = list_users()
    w = tk.Toplevel()
    w.title("Liste des utilisateurs")
    tk.Label(w, text="Utilisateurs du domaine :", font=("Arial", 12, "underline")).pack(anchor="w", padx=10, pady=5)
    for u in users:
        tk.Label(w, text="• " + u).pack(anchor="w", padx=20)
    tk.Button(w, text="Fermer", command=w.destroy).pack(pady=10)

def manage_computers():
    host = socket.gethostname()
    w = tk.Toplevel()
    w.title("Gestion des ordinateurs")
    txt = tk.Text(w, wrap="word")
    # BitLocker local
    txt.insert("end", "=== BitLocker (C:) ===\n")
    txt.insert("end", bitlocker_status() + "\n\n")
    # LAPS local
    txt.insert("end", f"=== LAPS ({host}) ===\n")
    txt.insert("end", get_laps_password(host) + "\n")
    txt.pack(expand=True, fill="both", padx=10, pady=10)
    tk.Button(w, text="Fermer", command=w.destroy).pack(pady=5)
