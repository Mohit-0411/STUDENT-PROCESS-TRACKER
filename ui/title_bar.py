import os
import customtkinter as ctk
from config import PRIMARY, CARD, LOGO_FILE

try:
    from PIL import Image          # needed only for showing the logo
except ImportError:
    Image = None


class TitleBar(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color=PRIMARY, corner_radius=0)
        ctk.CTkLabel(self, text="Student Process Tracker",
                     font=("Arial", 22, "bold"), text_color=CARD).pack(pady=15)
        self._add_logo()

    def _add_logo(self):
        """Shows logo.png at the left. Does nothing if the file is missing."""
        if Image is None or not os.path.exists(LOGO_FILE):
            return
        picture = Image.open(LOGO_FILE)
        scale = min(42 / picture.height, 210 / picture.width)
        size = (max(1, int(picture.width * scale)), max(1, int(picture.height * scale)))
        badge = ctk.CTkFrame(self, fg_color=CARD, corner_radius=8)
        badge.place(x=15, rely=0.5, anchor="w")
        image = ctk.CTkImage(light_image=picture, size=size)
        ctk.CTkLabel(badge, image=image, text="").pack(padx=8, pady=4)
