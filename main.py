import ctypes
import sys
import os

def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

def run_app():
    # on libère la console pour ne plus l’afficher
    try:
        ctypes.windll.kernel32.FreeConsole()
    except Exception:
        pass

    from gui import main_window
    main_window.launch_main_window()

if __name__ == "__main__":
    if not is_admin():
        # relance en admin
        script = os.path.abspath(sys.argv[0])
        params = " ".join([f'"{arg}"' for arg in sys.argv[1:]])
        ctypes.windll.shell32.ShellExecuteW(
            None, "runas", sys.executable, f'"{script}" {params}', None, 1
        )
        sys.exit()
    else:
        run_app()
