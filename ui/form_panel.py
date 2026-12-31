import customtkinter as ctk
from config import (PRIMARY, ACCENT, BG_COLOR, CARD, TEXT, BORDER,
                    ENTRY_LOOK, PANEL_LOOK, OUTLINE, STAGES, solid)

# (label, data key, column in a database row)
FIELDS = [("Name", "name", 2), ("Phone", "phone", 3), ("Email", "email", 4),
          ("Course Interested", "course", 5), ("Country", "country", 6),
          ("University", "university", 7), ("Stage", "stage", 8), ("Notes", "notes", 9)]
TITLE = "Application Details"


class FormPanel(ctk.CTkFrame):
    def __init__(self, master, on_add, on_update, on_delete, on_clear):
        super().__init__(master, **PANEL_LOOK)
        self.title = ctk.CTkLabel(self, text=TITLE, font=("Arial", 16, "bold"), text_color=PRIMARY)
        self.title.grid(row=0, column=0, columnspan=2, padx=20, pady=(12, 6))

        self.entries = {}
        for row, (text, key, _) in enumerate(FIELDS, start=1):
            ctk.CTkLabel(self, text=text + ":", font=("Arial", 12), text_color=TEXT).grid(
                row=row, column=0, sticky="w", padx=(20, 10), pady=3)
            if key == "stage":
                widget = self.stage_box = self._make_stage_box()
            else:
                widget = self.entries[key] = ctk.CTkEntry(self, width=270, **ENTRY_LOOK)
            widget.grid(row=row, column=1, padx=(0, 20), pady=3)

        self.buttons = ctk.CTkFrame(self, fg_color="transparent")
        self.buttons.grid(row=9, column=0, columnspan=2, padx=20, pady=(8, 12))
        specs = [("Add Application", solid(PRIMARY), on_add), ("Update", solid(PRIMARY), on_update),
                 ("Delete", solid(TEXT), on_delete), ("Clear Form", OUTLINE, on_clear)]
        for i, (text, look, command) in enumerate(specs):
            ctk.CTkButton(self.buttons, text=text, width=130, command=command, **look).grid(
                row=i // 2, column=i % 2, padx=5, pady=3)

    def _make_stage_box(self):
        box = ctk.CTkComboBox(self, values=STAGES, width=270, state="readonly",
                              fg_color=BG_COLOR, border_color=BORDER, border_width=1,
                              text_color=TEXT, button_color=PRIMARY, button_hover_color=ACCENT,
                              dropdown_fg_color=CARD, dropdown_text_color=TEXT,
                              dropdown_hover_color=BG_COLOR)
        box.set(STAGES[0])
        return box

    def read(self):
        data = {key: entry.get().strip() for key, entry in self.entries.items()}
        data["stage"] = self.stage_box.get()
        return data

    def fill(self, row):
        for _, key, index in FIELDS:
            if key == "stage":
                self.stage_box.set(row[index])
            else:
                self.entries[key].delete(0, "end")
                self.entries[key].insert(0, row[index])
        self.title.configure(text=f"{TITLE}   |   Student ID: {row[1]}")

    def clear(self):
        for entry in self.entries.values():
            entry.delete(0, "end")
        self.stage_box.set(STAGES[0])
        self.title.configure(text=TITLE)
