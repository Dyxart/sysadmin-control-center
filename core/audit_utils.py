import subprocess

def list_installed_apps():
    cmd = [
        "powershell",
        "Get-ItemProperty HKLM:\\Software\\Wow6432Node\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\* | "
        "Select-Object DisplayName, DisplayVersion | ConvertTo-Json"
    ]
    p = subprocess.run(cmd, capture_output=True, text=True)
    return p.stdout.strip()

def get_bios_version():
    p = subprocess.run(
        ["powershell", "Get-WmiObject Win32_BIOS | Select-Object -ExpandProperty SMBIOSBIOSVersion"],
        capture_output=True, text=True
    )
    return p.stdout.strip()

def check_boot_options():
    # stub à remplacer par du vrai WMI/parsing BIOS
    return {"USB": True, "PXE": False}

def detect_bios_password():
    # stub à compléter selon constructeur
    return False
