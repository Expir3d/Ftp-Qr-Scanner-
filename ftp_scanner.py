import os
import sys
import customtkinter as ctk
import cv2
from PIL import Image

# Initialize theme
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("dark-blue")

class FTPScanner(ctk.CTk):
    """
    Main application class for the FTP QR Code Scanner.
    Detects FTP URLs from QR codes via the webcam and creates
    Windows Network Shortcuts for them.
    """
    
    def __init__(self):
        super().__init__()

        self.title("Neural Link - FTP Scanner")
        self.geometry("800x650")
        self.resizable(False, False)
        
        # Grid layout config
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        # Internal state
        self._is_running = True
        self._scan_y_pos = 0
        self._scan_direction = 5
        self._camera = cv2.VideoCapture(0)
        self._qr_detector = cv2.QRCodeDetector()
        
        self._setup_ui()
        self._process_camera_feed()

    def _setup_ui(self):
        """Sets up the UI elements"""
        
        # Header
        self.header_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        self.header_frame.grid(row=0, column=0, pady=(20, 10), sticky="ew")
        
        self.title_lbl = ctk.CTkLabel(
            self.header_frame, 
            text="NETWORK INTERFACE :: WAITING FOR TARGET", 
            font=("Consolas", 20, "bold"),
            text_color="#00FFFF"
        )
        self.title_lbl.pack()

        # Viewport
        self.viewport = ctk.CTkFrame(
            self, width=640, height=480, 
            corner_radius=15, border_width=2, border_color="#333333"
        )
        self.viewport.grid(row=1, column=0, padx=20, pady=10)
        
        self.video_feed = ctk.CTkLabel(self.viewport, text="", width=640, height=480)
        self.video_feed.pack(padx=2, pady=2)

        # Footer Status
        self.status_lbl = ctk.CTkLabel(
            self, 
            text="STATUS: SCANNING...", 
            font=("Consolas", 14),
            text_color="gray"
        )
        self.status_lbl.grid(row=2, column=0, pady=(0, 20))

        # Controls
        self.abort_btn = ctk.CTkButton(
            self, 
            text="ABORT MISSION", 
            fg_color="#FF4444", 
            hover_color="#CC0000",
            command=self._shutdown,
            font=("Consolas", 12, "bold")
        )
        self.abort_btn.grid(row=3, column=0, pady=(0, 20))

    def _draw_hud(self, frame):
        """Renders the scanning laser and HUD overlay on the camera frame."""
        h, w, _ = frame.shape
        
        overlay = frame.copy()
        
        # Animate scanner laser
        self._scan_y_pos += self._scan_direction
        if self._scan_y_pos > h - 50 or self._scan_y_pos < 50:
            self._scan_direction *= -1

        # Draw laser line and glow
        cv2.line(overlay, (0, self._scan_y_pos), (w, self._scan_y_pos), (255, 255, 0), 2)
        cv2.rectangle(overlay, (0, self._scan_y_pos - 20), (w, self._scan_y_pos + 20), (255, 255, 0), -1)
        
        # Apply overlay with transparency
        cv2.addWeighted(overlay, 0.2, frame, 0.8, 0, frame)

        # Draw corner brackets for that sci-fi feel
        hud_color = (0, 255, 255)
        thickness = 2
        length = 40
        
        # Corners: Top-Left, Top-Right, Bottom-Left, Bottom-Right
        corners = [
            ((20, 20), (20 + length, 20), (20, 20 + length)),
            ((w - 20, 20), (w - 20 - length, 20), (w - 20, 20 + length)),
            ((20, h - 20), (20 + length, h - 20), (20, h - 20 - length)),
            ((w - 20, h - 20), (w - 20 - length, h - 20), (w - 20, h - 20 - length))
        ]
        
        for p1, p2, p3 in corners:
            cv2.line(frame, p1, p2, hud_color, thickness)
            cv2.line(frame, p1, p3, hud_color, thickness)

        return frame

    def _process_camera_feed(self):
        """Main loop for reading the camera and updating the UI."""
        if not self._is_running:
            return

        success, frame = self._camera.read()
        if success:
            data, _, _ = self._qr_detector.detectAndDecode(frame)

            if data and data.startswith("ftp://"):
                self._handle_target_acquired(data)
                return  # Stop the camera loop since we found it

            frame = self._draw_hud(frame)

            # Convert BGR (OpenCV) to RGB (PIL) to Tkinter image
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            pil_img = Image.fromarray(rgb_frame)
            ctk_img = ctk.CTkImage(light_image=pil_img, dark_image=pil_img, size=(640, 480))
            
            self.video_feed.configure(image=ctk_img)
            # Retain a reference to avoid garbage collection
            self.video_feed.image = ctk_img

        # Schedule the next frame processing
        self.after(10, self._process_camera_feed)

    def _create_windows_shortcut(self, url, name="Scanned FTP Server"):
        """Creates a .url file in the Windows Network Shortcuts folder."""
        appdata = os.getenv('APPDATA')
        if not appdata:
            return False, "APPDATA environment variable not found"

        target_dir = os.path.join(appdata, "Microsoft", "Windows", "Network Shortcuts")
        os.makedirs(target_dir, exist_ok=True)

        shortcut_path = os.path.join(target_dir, f"{name}.url")
        
        try:
            with open(shortcut_path, "w") as f:
                f.write(f"[InternetShortcut]\nURL={url}\n")
            return True, shortcut_path
        except Exception as e:
            return False, str(e)

    def _handle_target_acquired(self, url):
        """Processes the successfully decoded FTP URL."""
        print(f"[*] Target Acquired: {url}")
        
        # Update UI to reflect success
        self.title_lbl.configure(text="ACCESS GRANTED :: CONNECTING...", text_color="#00FF00")
        self.viewport.configure(border_color="#00FF00")
        self.status_lbl.configure(text=f"TARGET: {url}", text_color="#00FF00")
        
        success, _ = self._create_windows_shortcut(url)
        
        if success:
            self.status_lbl.configure(text="DEPLOYING EXPLORER...", text_color="#00FF00")
            # Open the location in explorer after a short delay
            self.after(1000, lambda: os.system(f'explorer "{url}"'))
            self.after(2000, self._shutdown)
        else:
            self.status_lbl.configure(text="ERROR CREATING SHORTCUT", text_color="red")

    def _shutdown(self):
        """Cleans up resources and closes the app."""
        self._is_running = False
        if self._camera.isOpened():
            self._camera.release()
        self.destroy()

def main():
    try:
        app = FTPScanner()
        app.mainloop()
    except Exception as e:
        print(f"[!] Fatal error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()