import subprocess

def bitlocker_status():
    p = subprocess.run(["manage-bde", "-status", "C:"], capture_output=True, text=True)
    return p.stdout.strip()
