import subprocess

def get_laps_password(computer_name):
    cmd = [
        "powershell",
        f"Get-AdmPwdPassword -ComputerName {computer_name} | "
        "Select-Object Password | ConvertTo-Json"
    ]
    p = subprocess.run(cmd, capture_output=True, text=True)
    return p.stdout.strip()
