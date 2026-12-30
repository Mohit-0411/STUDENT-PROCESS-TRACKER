"""Settings: colours, widget looks and stages. Change them here only."""
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOGO_FILE = os.path.join(BASE_DIR, "logo.png")

# Oxford International brand colours + neutrals
PRIMARY = "#008783"    # title bar, table header, buttons, selected row
ACCENT = "#02ABB0"     # stage numbers, hover effects
BG_COLOR = "#F1F4F8"   # window background
CARD = "#FFFFFF"       # panels and cards
TEXT = "#263238"       # normal text
BORDER = "#D9E0E7"     # thin lines around boxes

ENTRY_LOOK = dict(fg_color=BG_COLOR, border_color=BORDER, border_width=1, text_color=TEXT)
PANEL_LOOK = dict(fg_color=CARD, border_color=BORDER, border_width=1, corner_radius=10)
OUTLINE = dict(fg_color=CARD, hover_color=BG_COLOR, text_color=PRIMARY,
               border_width=1, border_color=BORDER)


def solid(colour):
    """Filled button in one palette colour."""
    return dict(fg_color=colour, hover_color=ACCENT, text_color=CARD)


STAGES = ["Counselling", "Documents Collected", "Offer Applied", "Offer Received",
          "Pre-CAS Interview", "Tuition Fee Payment", "CAS Documents", "CAS Received",
          "Visa Application", "Visa Received", "Enrollment"]

# Old stage names -> new names (updated automatically at startup)
STAGE_RENAMES = {"Inquiry": "Counselling", "Applied": "Offer Applied",
                 "Visa Process": "Visa Application", "Enrolled / Closed": "Enrollment"}
