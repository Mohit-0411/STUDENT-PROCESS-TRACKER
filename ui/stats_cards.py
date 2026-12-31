from collections import Counter
import customtkinter as ctk
from config import PRIMARY, ACCENT, TEXT, PANEL_LOOK, STAGES

CARDS_PER_ROW = 7


class StatsCards(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color="transparent")
        for col in range(CARDS_PER_ROW):
            self.grid_columnconfigure(col, weight=1, uniform="card")

        self.total_students = self._make_card("Total Students", 0, PRIMARY)
        self.total_apps = self._make_card("Total Applications", 1, PRIMARY)
        self.stages = {stage: self._make_card(stage, i, ACCENT)
                       for i, stage in enumerate(STAGES, start=2)}

    def _make_card(self, title, position, colour):
        card = ctk.CTkFrame(self, **PANEL_LOOK)
        card.grid(row=position // CARDS_PER_ROW, column=position % CARDS_PER_ROW,
                  padx=5, pady=3, sticky="ew")
        value = ctk.CTkLabel(card, text="0", font=("Arial", 18, "bold"), text_color=colour)
        value.pack(pady=(3, 0))
        ctk.CTkLabel(card, text=title, font=("Arial", 11), text_color=TEXT).pack(pady=(0, 4))
        return value

    def show(self, rows):
        counts = Counter(row[8] for row in rows)
        self.total_apps.configure(text=str(len(rows)))
        self.total_students.configure(text=str(len({row[1] for row in rows})))
        for stage, label in self.stages.items():
            label.configure(text=str(counts[stage]))
