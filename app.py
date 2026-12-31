"""Main window: builds the components and connects them to the database."""
import customtkinter as ctk
from config import BG_COLOR
from database import Database
from ui.title_bar import TitleBar
from ui.stats_cards import StatsCards


class TrackerApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Student Process Tracker")
        self.geometry("1200x700")
        self.after(0, lambda: self.state("zoomed"))
        self.configure(fg_color=BG_COLOR)

        self.db = Database()

        self._build_layout()

    def _build_layout(self):
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(2, weight=1)

        TitleBar(self).grid(row=0, column=0, columnspan=2, sticky="ew")
        self.stats = StatsCards(self)
        self.stats.grid(row=1, column=0, columnspan=2, sticky="ew", padx=10, pady=6)
