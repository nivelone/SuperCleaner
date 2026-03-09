import os
import shutil
import ctypes

# List of folders to clean
TARGET_FOLDERS = [
    os.path.expandvars(r'%LOCALAPPDATA%\Temp'), # User Temp
    r'C:\Windows\Temp',                         # System Temp
    r'C:\Windows\Prefetch'                      # Prefetch
]

def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

def clean_folders():
    if not is_admin():
        print("!!! WARNING: Not running as Admin. System folders will be skipped. !!!\n")

    for folder in TARGET_FOLDERS:
        print(f"--- Cleaning: {folder} ---")
        if not os.path.exists(folder):
            print(f"Folder {folder} not found. Skipping.")
            continue

        for item in os.listdir(folder):
            item_path = os.path.join(folder, item)
            try:
                if os.path.isfile(item_path) or os.path.islink(item_path):
                    os.unlink(item_path)
                elif os.path.isdir(item_path):
                    shutil.rmtree(item_path)
                print(f"Successfully removed: {item}")
            except Exception:
                # Silently skip files in use
                pass
    print("\nCleanup Complete!")

if __name__ == "__main__":
    clean_folders()