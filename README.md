# Neural Link: FTP QR Scanner

A futuristic, sci-fi-themed desktop application built with Python and `customtkinter` that utilizes your webcam to scan QR codes containing FTP links. Once a valid FTP link is detected, it automatically generates a Windows Network Shortcut and opens the FTP location directly in Windows File Explorer.

## 🚀 Features

- **Real-Time QR Scanning**: Uses OpenCV to detect and decode QR codes instantly.
- **Sci-Fi UI/UX**: Built with CustomTkinter for a sleek, modern, "Neural Link" style interface complete with a HUD overlay and scanning laser animations.
- **Automatic Windows Integration**: Detects `ftp://` URLs and instantly provisions a Network Shortcut in your Windows AppData folder, mapping the server directly to your Explorer.
- **Standalone Builder**: Includes a simple build script to compile the scanner into a single executable using PyInstaller.

## 🛠️ Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/ftp-qr-scanner.git
   cd ftp-qr-scanner
   ```

2. **Install the required dependencies:**
   Make sure you have Python 3.8+ installed.
   ```bash
   pip install -r requirements.txt
   ```

## 🎮 Usage

Simply run the main script to start the scanner:

```bash
python ftp_scanner.py
```

1. Hold up a QR code containing an `ftp://` link to your webcam.
2. The HUD will detect the target and automatically lock on.
3. The app will provision the network location and launch Windows Explorer straight to that directory!

## 📦 Building the Executable

If you want to distribute this as a standalone `.exe` without requiring Python to be installed, you can use the included build script:

```bash
python build.py
```
*Note: Make sure you have PyInstaller installed (`pip install pyinstaller`). The output will be located in the same directory.*

## 📝 License

This project is open-source and available under the MIT License. Feel free to fork, modify, and improve!
