"""Main window: builds the components and connects them to the database."""
import csv
import customtkinter as ctk
from tkinter import messagebox, filedialog
from config import BG_COLOR, STAGE_RENAMES
from database import Database
from student import Student
from validation import validate
from ui.title_bar import TitleBar
from ui.stats_cards import StatsCards
from ui.form_panel import FormPanel
from ui.table_panel import TablePanel, COLUMNS


def clean_rows(rows):
    return [["" if value is None else value for value in row] for row in rows]


class TrackerApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Student Process Tracker")
        self.geometry("1200x700")
        self.after(0, lambda: self.state("zoomed"))
        self.configure(fg_color=BG_COLOR)

        self.db = Database()
        for old, new in STAGE_RENAMES.items():
            self.db.rename_stage(old, new)

        self._build_layout()
        self.widget_scale = 1.0
        self.reload()
        self.after(500, self._fit_to_screen)

    def _build_layout(self):
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(2, weight=1)

        TitleBar(self).grid(row=0, column=0, columnspan=2, sticky="ew")
        self.stats = StatsCards(self)
        self.stats.grid(row=1, column=0, columnspan=2, sticky="ew", padx=10, pady=6)
        self.form = FormPanel(self, on_add=self.add, on_update=self.update_selected,
                              on_delete=self.delete_selected, on_clear=self.clear_form)
        self.form.grid(row=2, column=0, sticky="ns", padx=(15, 7), pady=(0, 15))
        self.table = TablePanel(self, on_search=self.search, on_show_all=self.show_all,
                                on_export=self.export_csv, on_select=self.fill_form)
        self.table.grid(row=2, column=1, sticky="nsew", padx=(7, 15), pady=(0, 15))

    # ---------- Data ----------
    def all_rows(self):
        return clean_rows(self.db.get_all_applications())

    def reload(self):
        """One query refreshes both the table and the cards."""
        rows = self.all_rows()
        self.table.show(rows)
        self.stats.show(rows)

    # ---------- Form actions ----------
    def clear_form(self):
        self.form.clear()
        self.table.clear_selection()

    def fill_form(self):
        row = self.table.selected_row()
        if row is not None:
            self.form.fill(row)

    def _valid_input(self, selected=None):
        """Returns the form data, or None after showing the error."""
        data = self.form.read()
        error = validate(data, self.db, selected)
        if error:
            messagebox.showerror(*error)
            return None
        return data

    def _student(self, data):
        return Student(data["name"], data["phone"], data["email"], data["course"],
                       data["country"], data["university"], data["stage"], data["notes"])

    def _finish(self):
        self.clear_form()
        self.reload()

    def add(self):
        data = self._valid_input()
        if data is None:
            return
        student_id, is_new = self.db.add_student(self._student(data))
        messagebox.showinfo("Success", f"New student added with Student ID {student_id}." if is_new
                            else f"Application added to existing Student ID {student_id}.")
        self._finish()

    def update_selected(self):
        selected = self.table.selected_row()
        if selected is None:
            messagebox.showwarning("Select an application",
                                   "Click a row in the table first, edit the details, then click Update.")
            return
        data = self._valid_input(selected)
        if data is None:
            return
        self.db.update_application(selected[0], self._student(data))
        messagebox.showinfo("Success", "Updated successfully!\n"
                            "(Name, phone and email are shared by all applications of this student.)")
        self._finish()

    def delete_selected(self):
        selected = self.table.selected_row()
        if selected is None:
            messagebox.showwarning("Select an application", "Click a row in the table first.")
            return
        if not messagebox.askyesno(
                "Confirm delete",
                f"Delete the application of '{selected[2]}' to '{selected[7]}'?\n"
                "(If it is the student's last application, the student is removed too.)"):
            return
        self.db.delete_application(selected[0])
        self._finish()

    # ---------- Table actions ----------
    def search(self):
        name = self.table.search_entry.get().strip()
        rows = clean_rows(self.db.search_student(name)) if name else self.all_rows()
        self.table.show(rows)
        if name and not rows:
            messagebox.showinfo("Search", "No matching students found.")

    def show_all(self):
        self.table.search_entry.delete(0, "end")
        self.table.show(self.all_rows())

    def export_csv(self):
        rows = self.db.get_all_applications()
        if not rows:
            messagebox.showinfo("Export", "There is nothing to export.")
            return
        path = filedialog.asksaveasfilename(
            defaultextension=".csv", filetypes=[("CSV file (opens in Excel)", "*.csv")],
            initialfile="students.csv")
        if not path:
            return
        with open(path, "w", newline="", encoding="utf-8-sig") as file:
            writer = csv.writer(file)
            writer.writerow(COLUMNS)
            writer.writerows(row[1:] for row in rows)
        messagebox.showinfo("Export", "Exported successfully!")

    # ---------- Small screens ----------
    def _fit_to_screen(self):
        self.update_idletasks()
        buttons = self.form.buttons
        needed = buttons.winfo_rooty() + buttons.winfo_height() - self.winfo_rooty() + 12
        available = self.winfo_height()
        if available > 200 and needed > available:
            self.widget_scale = max(0.6, self.widget_scale * available / needed)
            ctk.set_widget_scaling(self.widget_scale)
