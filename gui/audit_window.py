import tkinter as tk
from core.audit_utils import (
    list_installed_apps,
    get_bios_version,
    check_boot_options,
    detect_bios_password
)

def open_window():
    win = tk.Toplevel()
    win.title("Audit Machine")
    win.geometry("300x250")

    tk.Button(win, text="➡️ Applications installées",
              width=25, command=show_apps).pack(pady=5)
    tk.Button(win, text="➡️ Version BIOS",
              width=25, command=show_bios).pack(pady=5)
    tk.Button(win, text="➡️ Options de boot",
              width=25, command=show_boot).pack(pady=5)
    tk.Button(win, text="➡️ Mot de passe BIOS",
              width=25, command=show_bios_pwd).pack(pady=5)
    tk.Button(win, text="🔄 Tout lancer",
              width=25, command=run_all).pack(pady=10)

def show_apps():
    data = list_installed_apps()
    _show_text("Applications installées", data)

def show_bios():
    data = get_bios_version()
    _show_text("Version BIOS", data)

def show_boot():
    opts = check_boot_options()
    data = f"USB : {opts['USB']}\nPXE : {opts['PXE']}"
    _show_text("Options de boot", data)

def show_bios_pwd():
    pwd = detect_bios_password()
    _show_text("Mot de passe BIOS détecté ?", str(pwd))

def run_all():
    txt = []
    txt.append("=== Applications ===\n" + list_installed_apps())
    txt.append("\n=== BIOS ===\n" + get_bios_version())
    opts = check_boot_options()
    txt.append(f"\n=== Boot ===\nUSB: {opts['USB']}, PXE: {opts['PXE']}")
    txt.append("\n=== BIOS password ===\n" + str(detect_bios_password()))
    _show_text("Audit complet", "\n".join(txt))

def _show_text(title, content):
    w = tk.Toplevel()
    w.title(title)
    t = tk.Text(w, wrap="word")
    t.insert("end", content)
    t.pack(expand=True, fill="both", padx=10, pady=10)
    tk.Button(w, text="Fermer", command=w.destroy).pack(pady=5)
