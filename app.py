"""Main window: builds the components and connects them to the database."""
import customtkinter as ctk
from config import BG_COLOR


class TrackerApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Student Process Tracker")
        self.geometry("1200x700")
        self.after(0, lambda: self.state("zoomed"))
        self.configure(fg_color=BG_COLOR)
