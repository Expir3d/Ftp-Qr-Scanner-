import PyInstaller.__main__
import customtkinter
import os

# --- AUTO-DETECT PATHS ---
current_dir = os.path.dirname(os.path.abspath(__file__))
script_path = os.path.join(current_dir, "ftp_scanner.py")
target_folder = r"G:\0.01 PROJECTS\0.4 FTP"

# --- RUN BUILDER ---
ctk_path = os.path.dirname(customtkinter.__file__)

print(f"🚀 Building: {script_path}")

# Check if scanner file exists before building
if not os.path.exists(script_path):
    print(f"❌ ERROR: ftp_scanner.py not found at: {script_path}")
    exit()

PyInstaller.__main__.run([
    script_path,
    '--onefile',
    '--noconsole',
    '--name=FTP_Scanner',
    f'--add-data={ctk_path}{os.pathsep}customtkinter',
    f'--distpath={target_folder}',
    f'--workpath={target_folder}\\build_temp',
    f'--specpath={target_folder}',
    '--clean',
])
print("✅ DONE!")