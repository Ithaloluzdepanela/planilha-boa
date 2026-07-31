"""Estilo QSS neo-brutalist e configuração matplotlib combinando com o tema."""

from src.config import ACCENT_COLOR

BG = "#0a0a0a"
SURFACE = "#1a1a1a"
SURFACE_ALT = "#222222"
BORDER = "#3a3a3a"
TEXT = "#ffffff"
TEXT_MUTED = "#888888"
POSITIVE = "#2ecc40"
NEGATIVE = "#ff4136"

FONT_FAMILY = '"Archivo Narrow", "Oswald", "Arial Narrow", "Segoe UI", sans-serif'

QSS = f"""
QWidget {{
    background-color: {BG};
    color: {TEXT};
    font-family: {FONT_FAMILY};
    font-size: 13px;
}}

QMainWindow {{
    background-color: {BG};
}}

/* Sidebar */
QListWidget#sidebar {{
    background-color: {SURFACE};
    border: none;
    border-right: 2px solid {ACCENT_COLOR};
    padding: 12px 8px;
    outline: none;
}}

QListWidget#sidebar::item {{
    padding: 12px 14px;
    border: 1px solid transparent;
    border-radius: 0px;
    margin-bottom: 4px;
    color: {TEXT_MUTED};
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 1px;
}}

QListWidget#sidebar::item:selected {{
    background-color: {ACCENT_COLOR};
    color: #0a0a0a;
    border: 1px solid {ACCENT_COLOR};
}}

QListWidget#sidebar::item:hover:!selected {{
    background-color: {SURFACE_ALT};
    color: {TEXT};
    border: 1px solid {BORDER};
}}

/* Cards / surfaces */
QFrame#card {{
    background-color: {SURFACE};
    border: 2px solid {BORDER};
    border-radius: 0px;
}}

QLabel#statValue {{
    font-size: 32px;
    font-weight: 800;
    color: {TEXT};
}}

QLabel#statLabel {{
    font-size: 11px;
    color: {TEXT_MUTED};
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 1.5px;
}}

QLabel#pageTitle {{
    font-size: 22px;
    font-weight: 800;
    color: {TEXT};
    text-transform: uppercase;
    letter-spacing: 1px;
    padding: 4px 0 12px 0;
    border-bottom: 2px solid {ACCENT_COLOR};
}}

/* Inputs */
QLineEdit, QComboBox, QDateEdit, QDoubleSpinBox, QSpinBox, QTextEdit {{
    background-color: {SURFACE_ALT};
    border: 1px solid #555555;
    border-radius: 0px;
    padding: 6px 8px;
    color: {TEXT};
    selection-background-color: {ACCENT_COLOR};
    selection-color: #0a0a0a;
}}

QLineEdit:focus, QComboBox:focus, QDateEdit:focus, QDoubleSpinBox:focus, QSpinBox:focus, QTextEdit:focus {{
    border: 1px solid {ACCENT_COLOR};
}}

QComboBox::drop-down {{
    border: none;
    width: 24px;
}}

QComboBox QAbstractItemView {{
    background-color: {SURFACE_ALT};
    border: 2px solid {BORDER};
    selection-background-color: {ACCENT_COLOR};
    selection-color: #0a0a0a;
    color: {TEXT};
}}

/* Buttons */
QPushButton {{
    background-color: {ACCENT_COLOR};
    color: #0a0a0a;
    border: 2px solid {ACCENT_COLOR};
    border-radius: 0px;
    padding: 9px 18px;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 1px;
}}

QPushButton:hover {{
    background-color: {TEXT};
    border: 2px solid {TEXT};
}}

QPushButton:pressed {{
    background-color: {ACCENT_COLOR};
    border: 2px solid {TEXT};
}}

QPushButton#secondary {{
    background-color: {SURFACE};
    color: {TEXT};
    border: 2px solid {BORDER};
}}

QPushButton#secondary:hover {{
    background-color: {SURFACE_ALT};
    border: 2px solid {TEXT};
}}

/* Table */
QTableView {{
    background-color: {SURFACE};
    alternate-background-color: {SURFACE};
    gridline-color: {BORDER};
    border: 2px solid {BORDER};
    border-radius: 0px;
    selection-background-color: {ACCENT_COLOR};
    selection-color: #0a0a0a;
}}

QHeaderView::section {{
    background-color: {SURFACE_ALT};
    color: {TEXT};
    padding: 8px;
    border: none;
    border-bottom: 2px solid {ACCENT_COLOR};
    border-right: 1px solid {BORDER};
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 1px;
}}

QScrollBar:vertical {{
    background: {BG};
    width: 12px;
}}

QScrollBar::handle:vertical {{
    background: {BORDER};
    border-radius: 0px;
    min-height: 24px;
}}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
    height: 0px;
}}

QLabel {{
    color: {TEXT};
}}
"""


def aplicar_estilo_matplotlib():
    """Configura matplotlib rcParams para combinar com o tema neo-brutalist."""
    import matplotlib.pyplot as plt

    plt.rcParams.update({
        "figure.facecolor": "none",
        "axes.facecolor": "none",
        "savefig.facecolor": "none",
        "axes.edgecolor": BORDER,
        "axes.linewidth": 1.4,
        "axes.labelcolor": TEXT_MUTED,
        "axes.titlecolor": TEXT,
        "axes.titleweight": "bold",
        "axes.titlelocation": "left",
        "text.color": TEXT,
        "xtick.color": TEXT_MUTED,
        "ytick.color": TEXT_MUTED,
        "grid.color": BORDER,
        "grid.linewidth": 0.6,
        "axes.grid": True,
        "axes.grid.axis": "y",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.spines.left": False,
        "font.family": "sans-serif",
        "font.size": 9,
        "font.weight": "bold",
    })
