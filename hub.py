import sys
import os
import json
import shlex
import shutil
import ctypes
import subprocess
import webbrowser
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QGridLayout, QPushButton, QStackedWidget, QLabel, QLineEdit,
    QDialog, QFormLayout, QMessageBox, QFileDialog, QScrollArea,
    QFrame, QProgressBar, QCheckBox, QComboBox
)
from PyQt5.QtCore import Qt, QTimer, pyqtSignal, QRectF
from PyQt5.QtGui import QFont, QPixmap, QPainter, QPainterPath, QIcon, QPalette, QColor

if getattr(sys, "frozen", False):
    BASE_DIR = os.path.dirname(sys.executable)
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_FILE = os.path.join(BASE_DIR, "launcher_data.json")

BADGE_COLORS = [
    "#2563eb", "#7c3aed", "#db2777", "#ea580c",
    "#059669", "#0891b2", "#4f46e5", "#d97706"
]

TRANSLATIONS = {
    "en": {
        "programs": "Programs",
        "series": "Series",
        "pc_programs": "PC Programs",
        "web_series": "WEB Series",
        "back_home": "← Home",
        "back_series": "← Series",
        "search": "Search...",
        "next_ep": "▶ Next",
        "auto_mark_on": "Auto mark: ON",
        "auto_mark_off": "Auto mark: OFF",
        "reset": "Reset",
        "new_program": "New program",
        "edit_program": "Edit program",
        "new_series": "New series",
        "edit_series": "Edit series",
        "new_episode": "New episode",
        "edit_episode": "Edit episode",
        "add": "Add",
        "name": "Name:",
        "file": "File:",
        "any_dir": "Any folder:",
        "yes": "Yes",
        "no": "No",
        "args": "Arguments:",
        "optional": "Optional",
        "url": "Link (URL):",
        "status": "Status:",
        "watched": "Watched",
        "icon": "Icon:",
        "browse": "Browse",
        "delete": "Delete",
        "cancel": "Cancel",
        "save": "Save",
        "close": "Close",
        "settings": "Settings",
        "language": "Language:",
        "app_icon": "App icon:",
        "clear": "Clear",
        "dir_badge": "DIR",
        "seen_label": "Seen",
        "new_label": "New",
        "pc_count": "{count} programs",
        "web_count": "{series} series · {done}/{total} episodes",
        "ep_count_card": "{done} / {total} ep",
        "select_file": "Select file",
        "all_files": "All files (*.*)",
        "select_icon": "Select icon",
        "images_filter": "Images (*.png *.jpg *.jpeg *.ico *.webp *.bmp)",
        "confirm_delete_title": "Confirm delete",
        "confirm_delete_msg": "Are you sure you want to delete this item?",
        "missing_data": "Missing data",
        "enter_name": "Please enter a name.",
        "enter_path": "Please enter a file path.",
        "enter_url": "Please enter a link.",
        "run_dir_title": "{name} - Working directory",
        "launch_error": "Launch error",
        "done_title": "Done",
        "all_watched_msg": "All episodes in this series are already watched.",
        "reset_title": "Reset watch status",
        "reset_msg": "Are you sure you want to reset all episodes in this series?",
        "err_no_python": "Python was not found in PATH.",
        "err_no_java": "Java was not found in PATH.",
        "err_launch_code": "Failed to launch file (error code: {code})."
    },
    "hu": {
        "programs": "Programok",
        "series": "Sorozatok",
        "pc_programs": "PC Programok",
        "web_series": "WEB Sorozatok",
        "back_home": "← Főmenü",
        "back_series": "← Sorozatok",
        "search": "Keresés...",
        "next_ep": "▶ Következő",
        "auto_mark_on": "Auto pipa: BE",
        "auto_mark_off": "Auto pipa: KI",
        "reset": "Reset",
        "new_program": "Új program",
        "edit_program": "Program szerkesztése",
        "new_series": "Új sorozat",
        "edit_series": "Sorozat szerkesztése",
        "new_episode": "Új epizód",
        "edit_episode": "Epizód szerkesztése",
        "add": "Hozzáadás",
        "name": "Név:",
        "file": "Fájl:",
        "any_dir": "Mindegy hol fut:",
        "yes": "Igen",
        "no": "Nem",
        "args": "Paraméterek:",
        "optional": "Opcionális",
        "url": "Link (URL):",
        "status": "Állapot:",
        "watched": "Megnézve",
        "icon": "Ikon:",
        "browse": "Tallózás",
        "delete": "Törlés",
        "cancel": "Mégse",
        "save": "Mentés",
        "close": "Bezárás",
        "settings": "Beállítások",
        "language": "Nyelv:",
        "app_icon": "Program ikon:",
        "clear": "Törlés",
        "dir_badge": "MAPPA",
        "seen_label": "Látva",
        "new_label": "Új",
        "pc_count": "{count} program",
        "web_count": "{series} sorozat · {done}/{total} rész",
        "ep_count_card": "{done} / {total} rész",
        "select_file": "Fájl kiválasztása",
        "all_files": "Minden fájl (*.*)",
        "select_icon": "Ikon kiválasztása",
        "images_filter": "Képek (*.png *.jpg *.jpeg *.ico *.webp *.bmp)",
        "confirm_delete_title": "Törlés megerősítése",
        "confirm_delete_msg": "Biztosan törölni szeretnéd ezt az elemet?",
        "missing_data": "Hiányzó adat",
        "enter_name": "Adj meg egy nevet!",
        "enter_path": "Add meg a fájl elérési útját!",
        "enter_url": "Add meg a linket!",
        "run_dir_title": "{name} - Futtatási mappa",
        "launch_error": "Futtatási hiba",
        "done_title": "Kész!",
        "all_watched_msg": "Minden részt láttál már ebből a sorozatból.",
        "reset_title": "Nézettség törlése",
        "reset_msg": "Biztosan alaphelyzetbe állítod az összes epizódot?",
        "err_no_python": "Nem található telepített Python a PATH-ban.",
        "err_no_java": "Nem található telepített Java a PATH-ban.",
        "err_launch_code": "Nem sikerült elindítani a fájlt (hibakód: {code})."
    },
    "de": {
        "programs": "Programme",
        "series": "Serien",
        "pc_programs": "PC Programme",
        "web_series": "WEB Serien",
        "back_home": "← Start",
        "back_series": "← Serien",
        "search": "Suchen...",
        "next_ep": "▶ Nächste",
        "auto_mark_on": "Auto-Mark.: AN",
        "auto_mark_off": "Auto-Mark.: AUS",
        "reset": "Reset",
        "new_program": "Neues Programm",
        "edit_program": "Programm bearbeiten",
        "new_series": "Neue Serie",
        "edit_series": "Serie bearbeiten",
        "new_episode": "Neue Folge",
        "edit_episode": "Folge bearbeiten",
        "add": "Hinzufügen",
        "name": "Name:",
        "file": "Datei:",
        "any_dir": "Ordner egal:",
        "yes": "Ja",
        "no": "Nein",
        "args": "Parameter:",
        "optional": "Optional",
        "url": "Link (URL):",
        "status": "Status:",
        "watched": "Gesehen",
        "icon": "Symbol:",
        "browse": "Durchsuchen",
        "delete": "Löschen",
        "cancel": "Abbrechen",
        "save": "Speichern",
        "close": "Schließen",
        "settings": "Einstellungen",
        "language": "Sprache:",
        "app_icon": "App-Symbol:",
        "clear": "Entfernen",
        "dir_badge": "ORDNER",
        "seen_label": "Gesehen",
        "new_label": "Neu",
        "pc_count": "{count} Programme",
        "web_count": "{series} Serien · {done}/{total} Folgen",
        "ep_count_card": "{done} / {total} Folgen",
        "select_file": "Datei auswählen",
        "all_files": "Alle Dateien (*.*)",
        "select_icon": "Symbol auswählen",
        "images_filter": "Bilder (*.png *.jpg *.jpeg *.ico *.webp *.bmp)",
        "confirm_delete_title": "Löschen bestätigen",
        "confirm_delete_msg": "Möchtest du dieses Element wirklich löschen?",
        "missing_data": "Fehlende Daten",
        "enter_name": "Bitte gib einen Namen ein.",
        "enter_path": "Bitte gib einen Dateipfad ein.",
        "enter_url": "Bitte gib einen Link ein.",
        "run_dir_title": "{name} - Arbeitsverzeichnis",
        "launch_error": "Startfehler",
        "done_title": "Fertig",
        "all_watched_msg": "Alle Folgen dieser Serie wurden bereits gesehen.",
        "reset_title": "Status zurücksetzen",
        "reset_msg": "Möchtest du alle Folgen dieser Serie zurücksetzen?",
        "err_no_python": "Python wurde nicht im PATH gefunden.",
        "err_no_java": "Java wurde nicht im PATH gefunden.",
        "err_launch_code": "Datei konnte nicht gestartet werden (Fehlercode: {code})."
    }
}

LANG_OPTIONS = [
    ("en", "English"),
    ("hu", "Magyar"),
    ("de", "Deutsch")
]

STYLESHEET = """
QMainWindow, QDialog, QWidget#pageRoot, QWidget#scrollViewport, QWidget#scrollHolder {
    background-color: #0d1117;
    color: #e6edf3;
    font-family: 'Segoe UI', sans-serif;
}
QLabel {
    background-color: transparent;
    color: #e6edf3;
    font-family: 'Segoe UI', sans-serif;
}
QCheckBox {
    background-color: transparent;
    color: #e6edf3;
    spacing: 8px;
}
QComboBox {
    background-color: #161b22;
    border: 1px solid #30363d;
    border-radius: 8px;
    padding: 7px 12px;
    color: #e6edf3;
    font-size: 13px;
}
QComboBox:hover, QComboBox:focus {
    border: 1px solid #58a6ff;
}
QComboBox::drop-down {
    border: none;
    width: 24px;
}
QComboBox QAbstractItemView {
    background-color: #161b22;
    border: 1px solid #30363d;
    selection-background-color: #1f6feb;
    selection-color: #ffffff;
    color: #e6edf3;
}
QScrollArea {
    background-color: #0d1117;
    border: none;
}
QScrollBar:vertical {
    background: #0d1117;
    width: 8px;
    margin: 0px;
}
QScrollBar::handle:vertical {
    background: #30363d;
    border-radius: 4px;
    min-height: 30px;
}
QScrollBar::handle:vertical:hover {
    background: #484f58;
}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}
QLineEdit {
    background-color: #161b22;
    border: 1px solid #30363d;
    border-radius: 8px;
    padding: 8px 12px;
    color: #e6edf3;
    font-size: 13px;
}
QLineEdit:focus {
    border: 1px solid #58a6ff;
}
QPushButton#navBtn {
    background-color: #161b22;
    border: 1px solid #30363d;
    border-radius: 8px;
    padding: 8px 16px;
    font-weight: 600;
    font-size: 13px;
    color: #e6edf3;
}
QPushButton#navBtn:hover {
    background-color: #21262d;
    border-color: #58a6ff;
}
QPushButton#gearBtn {
    background-color: #161b22;
    border: 1px solid #262c36;
    border-radius: 10px;
    font-size: 18px;
    color: #8b949e;
}
QPushButton#gearBtn:hover {
    background-color: #21262d;
    color: #e6edf3;
    border-color: #58a6ff;
}
QPushButton#primaryBtn {
    background-color: #238636;
    border: 1px solid #2ea043;
    border-radius: 8px;
    padding: 8px 16px;
    font-weight: 600;
    font-size: 13px;
    color: white;
}
QPushButton#primaryBtn:hover {
    background-color: #2ea043;
}
QPushButton#accentBtn {
    background-color: #1f6feb;
    border: 1px solid #388bfd;
    border-radius: 8px;
    padding: 8px 16px;
    font-weight: 600;
    font-size: 13px;
    color: white;
}
QPushButton#accentBtn:hover {
    background-color: #388bfd;
}
QPushButton#dangerBtn {
    background-color: #161b22;
    border: 1px solid #f85149;
    border-radius: 8px;
    padding: 8px 14px;
    font-weight: 600;
    font-size: 13px;
    color: #f85149;
}
QPushButton#dangerBtn:hover {
    background-color: #da3633;
    color: white;
}
QPushButton#toggleOn {
    background-color: #132a1d;
    border: 1px solid #2ea043;
    border-radius: 8px;
    padding: 8px 14px;
    font-weight: 600;
    font-size: 12px;
    color: #3fb950;
}
QPushButton#toggleOff {
    background-color: #161b22;
    border: 1px solid #30363d;
    border-radius: 8px;
    padding: 8px 14px;
    font-weight: 600;
    font-size: 12px;
    color: #8b949e;
}
QPushButton#choiceOn {
    background-color: #1f6feb;
    border: 1px solid #58a6ff;
    border-radius: 8px;
    padding: 7px 20px;
    font-weight: 600;
    font-size: 13px;
    color: white;
}
QPushButton#choiceOff {
    background-color: #161b22;
    border: 1px solid #30363d;
    border-radius: 8px;
    padding: 7px 20px;
    font-weight: 600;
    font-size: 13px;
    color: #8b949e;
}
QPushButton#choiceOff:hover {
    background-color: #21262d;
    color: #e6edf3;
}
QPushButton#browseBtn {
    background-color: #21262d;
    border: 1px solid #30363d;
    border-radius: 8px;
    padding: 8px 12px;
    font-size: 12px;
    color: #e6edf3;
}
QPushButton#browseBtn:hover {
    border-color: #58a6ff;
}
QFrame#heroCardPc {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #161b22, stop:1 #10233d);
    border: 1px solid #30363d;
    border-radius: 22px;
}
QFrame#heroCardPc:hover {
    border: 1px solid #58a6ff;
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #1c2432, stop:1 #163054);
}
QFrame#heroCardWeb {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #161b22, stop:1 #241638);
    border: 1px solid #30363d;
    border-radius: 22px;
}
QFrame#heroCardWeb:hover {
    border: 1px solid #a371f7;
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #1e2232, stop:1 #301c4e);
}
QFrame#tileCard {
    background-color: #161b22;
    border: 1px solid #262c36;
    border-radius: 16px;
}
QFrame#tileCard:hover {
    background-color: #1c222b;
    border: 1px solid #58a6ff;
}
QFrame#tileCard[seen="true"] {
    background-color: #102318;
    border: 1px solid #2ea043;
}
QFrame#tileCard[seen="true"]:hover {
    background-color: #142d1f;
    border: 1px solid #3fb950;
}
QFrame#addCard {
    background-color: #10151c;
    border: 2px dashed #30363d;
    border-radius: 16px;
}
QFrame#addCard:hover {
    background-color: #161b22;
    border: 2px dashed #58a6ff;
}
QPushButton#checkBtn {
    background-color: #21262d;
    border: 1px solid #484f58;
    border-radius: 13px;
    color: transparent;
    font-weight: bold;
    font-size: 13px;
}
QPushButton#checkBtn:hover {
    border-color: #3fb950;
}
QPushButton#checkBtn[checked="true"] {
    background-color: #238636;
    border: 1px solid #3fb950;
    color: white;
}
QProgressBar {
    background-color: #21262d;
    border: none;
    border-radius: 3px;
    height: 6px;
}
QProgressBar::chunk {
    background-color: #2ea043;
    border-radius: 3px;
}
QMessageBox {
    background-color: #161b22;
    color: #e6edf3;
}
QMessageBox QPushButton {
    background-color: #21262d;
    border: 1px solid #30363d;
    border-radius: 6px;
    padding: 6px 16px;
    color: #e6edf3;
    min-width: 70px;
}
QMessageBox QPushButton:hover {
    border-color: #58a6ff;
}
"""


def apply_dark_titlebar(widget):
    if sys.platform != "win32":
        return
    try:
        hwnd = int(widget.winId())
        val = ctypes.c_int(1)
        dwm = ctypes.windll.dwmapi
        if dwm.DwmSetWindowAttribute(hwnd, 20, ctypes.byref(val), ctypes.sizeof(val)) != 0:
            dwm.DwmSetWindowAttribute(hwnd, 19, ctypes.byref(val), ctypes.sizeof(val))
    except Exception:
        pass


def apply_dark_palette(app):
    pal = QPalette()
    dark = QColor("#0d1117")
    mid = QColor("#161b22")
    text = QColor("#e6edf3")
    pal.setColor(QPalette.Window, dark)
    pal.setColor(QPalette.WindowText, text)
    pal.setColor(QPalette.Base, mid)
    pal.setColor(QPalette.AlternateBase, dark)
    pal.setColor(QPalette.ToolTipBase, mid)
    pal.setColor(QPalette.ToolTipText, text)
    pal.setColor(QPalette.Text, text)
    pal.setColor(QPalette.Button, mid)
    pal.setColor(QPalette.ButtonText, text)
    pal.setColor(QPalette.Highlight, QColor("#1f6feb"))
    pal.setColor(QPalette.HighlightedText, QColor("#ffffff"))
    app.setPalette(pal)


def load_data():
    default = {
        "settings": {"auto_mark": True, "app_icon": "", "lang": "en"},
        "pc": [],
        "web": []
    }
    if not os.path.exists(DATA_FILE):
        return default
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            raw = json.load(f)
        raw.setdefault("settings", {})
        raw["settings"].setdefault("auto_mark", True)
        raw["settings"].setdefault("app_icon", "")
        if raw["settings"].get("lang") not in TRANSLATIONS:
            raw["settings"]["lang"] = "en"
        raw.setdefault("pc", [])
        raw.setdefault("web", [])
        return raw
    except Exception:
        return default


def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


def tr(lang, key, **kwargs):
    table = TRANSLATIONS.get(lang, TRANSLATIONS["en"])
    text = table.get(key, TRANSLATIONS["en"].get(key, key))
    if kwargs:
        return text.format(**kwargs)
    return text


def make_rounded_pixmap(path, size):
    if not path or not os.path.exists(path):
        return None
    src = QPixmap(path)
    if src.isNull():
        return None
    scaled = src.scaled(size, size, Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
    x = (scaled.width() - size) // 2
    y = (scaled.height() - size) // 2
    cropped = scaled.copy(x, y, size, size)
    out = QPixmap(size, size)
    out.fill(Qt.transparent)
    painter = QPainter(out)
    painter.setRenderHint(QPainter.Antialiasing)
    clip = QPainterPath()
    clip.addRoundedRect(QRectF(0, 0, size, size), 14, 14)
    painter.setClipPath(clip)
    painter.drawPixmap(0, 0, cropped)
    painter.end()
    return out


def pick_badge_color(name):
    if not name:
        return BADGE_COLORS[0]
    return BADGE_COLORS[sum(ord(c) for c in name) % len(BADGE_COLORS)]


def split_args(args_str):
    if not args_str:
        return []
    parts = shlex.split(args_str, posix=False)
    cleaned = []
    for p in parts:
        if len(p) >= 2 and p[0] == '"' and p[-1] == '"':
            cleaned.append(p[1:-1])
        else:
            cleaned.append(p)
    return cleaned


def launch_file(path, cwd, args_str="", lang="en"):
    ext = os.path.splitext(path)[1].lower()
    arg_list = split_args(args_str)
    new_console = subprocess.CREATE_NEW_CONSOLE if sys.platform == "win32" else 0

    if ext == ".py":
        py = shutil.which("python") or shutil.which("py")
        if not py:
            raise RuntimeError(tr(lang, "err_no_python"))
        subprocess.Popen([py, path] + arg_list, cwd=cwd, creationflags=new_console)
        return

    if ext == ".pyw":
        pyw = shutil.which("pythonw") or shutil.which("pyw") or shutil.which("python")
        if not pyw:
            raise RuntimeError(tr(lang, "err_no_python"))
        subprocess.Popen([pyw, path] + arg_list, cwd=cwd)
        return

    if ext in (".bat", ".cmd"):
        subprocess.Popen(["cmd", "/c", path] + arg_list, cwd=cwd, creationflags=new_console)
        return

    if ext == ".ps1":
        subprocess.Popen(
            ["powershell", "-ExecutionPolicy", "Bypass", "-File", path] + arg_list,
            cwd=cwd,
            creationflags=new_console
        )
        return

    if ext == ".jar":
        java = shutil.which("java")
        if not java:
            raise RuntimeError(tr(lang, "err_no_java"))
        subprocess.Popen([java, "-jar", path] + arg_list, cwd=cwd)
        return

    if ext == ".exe":
        try:
            subprocess.Popen([path] + arg_list, cwd=cwd)
            return
        except OSError as e:
            if getattr(e, "winerror", None) != 740 or sys.platform != "win32":
                raise

    if sys.platform == "win32":
        res = ctypes.windll.shell32.ShellExecuteW(
            None, "open", path, args_str if args_str else None, cwd, 1
        )
        if res <= 32:
            raise RuntimeError(tr(lang, "err_launch_code", code=res))
    else:
        subprocess.Popen([path] + arg_list, cwd=cwd)


class HeroCard(QFrame):
    clicked = pyqtSignal()

    def __init__(self, obj_name, badge_text, title, subtitle):
        super().__init__()
        self.setObjectName(obj_name)
        self.setFixedSize(310, 270)
        self.setCursor(Qt.PointingHandCursor)

        lay = QVBoxLayout(self)
        lay.setContentsMargins(28, 28, 28, 28)
        lay.setSpacing(12)

        badge = QLabel(badge_text)
        badge.setFixedSize(64, 64)
        badge.setAlignment(Qt.AlignCenter)
        badge.setFont(QFont("Segoe UI", 22, QFont.Bold))
        badge.setStyleSheet("background-color: rgba(255, 255, 255, 0.08); border-radius: 16px;")
        badge.setAttribute(Qt.WA_TransparentForMouseEvents)

        self.lbl_title = QLabel(title)
        self.lbl_title.setFont(QFont("Segoe UI", 22, QFont.Bold))
        self.lbl_title.setAttribute(Qt.WA_TransparentForMouseEvents)

        self.lbl_sub = QLabel(subtitle)
        self.lbl_sub.setFont(QFont("Segoe UI", 11))
        self.lbl_sub.setStyleSheet("color: #8b949e;")
        self.lbl_sub.setWordWrap(True)
        self.lbl_sub.setAttribute(Qt.WA_TransparentForMouseEvents)

        lay.addWidget(badge)
        lay.addSpacing(8)
        lay.addWidget(self.lbl_title)
        lay.addWidget(self.lbl_sub)
        lay.addStretch()

    def set_title(self, text):
        self.lbl_title.setText(text)

    def set_subtitle(self, text):
        self.lbl_sub.setText(text)

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.LeftButton and self.rect().contains(event.pos()):
            self.clicked.emit()
        super().mouseReleaseEvent(event)


class TileCard(QFrame):
    left_clicked = pyqtSignal(object)
    edit_requested = pyqtSignal(object)
    seen_toggled = pyqtSignal(object)

    def __init__(self, item, mode="pc", lang="en"):
        super().__init__()
        self.item = item
        self.mode = mode
        self.setObjectName("tileCard")
        self.setFixedSize(176, 194)
        self.setCursor(Qt.PointingHandCursor)

        if mode == "episode" and item.get("seen"):
            self.setProperty("seen", "true")

        self.press_pos = None
        self.long_pressed = False
        self.press_timer = QTimer(self)
        self.press_timer.setSingleShot(True)
        self.press_timer.timeout.connect(self.trigger_long_press)

        lay = QVBoxLayout(self)
        lay.setContentsMargins(12, 10, 12, 12)
        lay.setSpacing(8)

        top_row = QHBoxLayout()
        top_row.setContentsMargins(0, 0, 0, 0)

        if mode == "pc" and item.get("ask_cwd"):
            dir_tag = QLabel(tr(lang, "dir_badge"))
            dir_tag.setStyleSheet(
                "background-color: #1b2838; color: #58a6ff; border: 1px solid #30363d; "
                "border-radius: 5px; padding: 1px 6px; font-size: 9px; font-weight: bold;"
            )
            dir_tag.setAttribute(Qt.WA_TransparentForMouseEvents)
            top_row.addWidget(dir_tag)
            top_row.addStretch()
        elif mode == "episode":
            status_lbl = QLabel(tr(lang, "seen_label") if item.get("seen") else tr(lang, "new_label"))
            status_color = "#3fb950" if item.get("seen") else "#8b949e"
            status_lbl.setStyleSheet(f"color: {status_color}; font-size: 10px; font-weight: 600;")
            status_lbl.setAttribute(Qt.WA_TransparentForMouseEvents)
            top_row.addWidget(status_lbl)
            top_row.addStretch()

            chk = QPushButton("✓" if item.get("seen") else "")
            chk.setObjectName("checkBtn")
            chk.setFixedSize(26, 26)
            chk.setProperty("checked", "true" if item.get("seen") else "false")
            chk.clicked.connect(lambda: self.seen_toggled.emit(self.item))
            top_row.addWidget(chk)
        else:
            spacer = QLabel("")
            spacer.setFixedHeight(18)
            spacer.setAttribute(Qt.WA_TransparentForMouseEvents)
            top_row.addWidget(spacer)

        lay.addLayout(top_row)

        icon_box = QLabel()
        icon_box.setFixedSize(64, 64)
        icon_box.setAlignment(Qt.AlignCenter)
        icon_box.setAttribute(Qt.WA_TransparentForMouseEvents)

        pix = make_rounded_pixmap(item.get("icon", ""), 64)
        if pix:
            icon_box.setPixmap(pix)
        else:
            name_txt = item.get("name", "?").strip()
            initials = "".join(w[0] for w in name_txt.split()[:2]).upper() or "?"
            color = pick_badge_color(name_txt)
            icon_box.setText(initials)
            icon_box.setFont(QFont("Segoe UI", 18, QFont.Bold))
            icon_box.setStyleSheet(
                f"background-color: {color}; color: white; border-radius: 14px;"
            )

        lay.addWidget(icon_box, alignment=Qt.AlignCenter)

        title = QLabel(item.get("name", ""))
        title.setAlignment(Qt.AlignCenter)
        title.setWordWrap(True)
        title.setFont(QFont("Segoe UI", 10, QFont.DemiBold))
        title.setMaximumHeight(42)
        title.setAttribute(Qt.WA_TransparentForMouseEvents)
        lay.addWidget(title)

        if mode == "series":
            eps = item.get("episodes", [])
            total = len(eps)
            done = sum(1 for e in eps if e.get("seen"))

            prog_lbl = QLabel(tr(lang, "ep_count_card", done=done, total=total))
            prog_lbl.setAlignment(Qt.AlignCenter)
            prog_lbl.setStyleSheet("color: #8b949e; font-size: 10px;")
            prog_lbl.setAttribute(Qt.WA_TransparentForMouseEvents)
            lay.addWidget(prog_lbl)

            bar = QProgressBar()
            bar.setTextVisible(False)
            bar.setMaximum(max(1, total))
            bar.setValue(done if total > 0 else 0)
            bar.setAttribute(Qt.WA_TransparentForMouseEvents)
            lay.addWidget(bar)
        else:
            lay.addStretch()

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.press_pos = event.pos()
            self.long_pressed = False
            self.press_timer.start(550)
        elif event.button() == Qt.RightButton:
            self.edit_requested.emit(self.item)
        super().mousePressEvent(event)

    def mouseMoveEvent(self, event):
        if self.press_timer.isActive() and self.press_pos is not None:
            if (event.pos() - self.press_pos).manhattanLength() > 12:
                self.press_timer.stop()
        super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.press_timer.stop()
            if not self.long_pressed and self.rect().contains(event.pos()):
                self.left_clicked.emit(self.item)
        super().mouseReleaseEvent(event)

    def trigger_long_press(self):
        self.long_pressed = True
        self.edit_requested.emit(self.item)


class AddCard(QFrame):
    clicked = pyqtSignal()

    def __init__(self, label_text):
        super().__init__()
        self.setObjectName("addCard")
        self.setFixedSize(176, 194)
        self.setCursor(Qt.PointingHandCursor)

        lay = QVBoxLayout(self)
        lay.setAlignment(Qt.AlignCenter)
        lay.setSpacing(8)

        plus = QLabel("+")
        plus.setFont(QFont("Segoe UI", 34, QFont.Light))
        plus.setStyleSheet("color: #58a6ff;")
        plus.setAlignment(Qt.AlignCenter)
        plus.setAttribute(Qt.WA_TransparentForMouseEvents)

        lbl = QLabel(label_text)
        lbl.setStyleSheet("color: #8b949e; font-size: 12px; font-weight: 600;")
        lbl.setAlignment(Qt.AlignCenter)
        lbl.setAttribute(Qt.WA_TransparentForMouseEvents)

        lay.addWidget(plus)
        lay.addWidget(lbl)

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.LeftButton and self.rect().contains(event.pos()):
            self.clicked.emit()
        super().mouseReleaseEvent(event)


class SettingsDialog(QDialog):
    def __init__(self, settings, parent=None):
        super().__init__(parent)
        self.lang = settings.get("lang", "en")
        self.dark_applied = False

        self.setWindowTitle(tr(self.lang, "settings"))
        self.setMinimumWidth(460)

        root = QVBoxLayout(self)
        root.setContentsMargins(22, 22, 22, 20)
        root.setSpacing(16)

        form = QFormLayout()
        form.setSpacing(14)

        self.lang_combo = QComboBox()
        current_idx = 0
        for idx, (code, label) in enumerate(LANG_OPTIONS):
            self.lang_combo.addItem(label, code)
            if code == self.lang:
                current_idx = idx
        self.lang_combo.setCurrentIndex(current_idx)
        form.addRow(tr(self.lang, "language"), self.lang_combo)

        self.icon_in = QLineEdit(settings.get("app_icon", ""))
        self.icon_in.setPlaceholderText(tr(self.lang, "optional"))

        icon_row = QWidget()
        icon_row.setStyleSheet("background-color: transparent;")
        ih = QHBoxLayout(icon_row)
        ih.setContentsMargins(0, 0, 0, 0)
        ih.setSpacing(8)

        browse_btn = QPushButton(tr(self.lang, "browse"))
        browse_btn.setObjectName("browseBtn")
        browse_btn.clicked.connect(self.browse_icon)

        clear_btn = QPushButton(tr(self.lang, "clear"))
        clear_btn.setObjectName("browseBtn")
        clear_btn.clicked.connect(lambda: self.icon_in.setText(""))

        ih.addWidget(self.icon_in)
        ih.addWidget(browse_btn)
        ih.addWidget(clear_btn)
        form.addRow(tr(self.lang, "app_icon"), icon_row)

        root.addLayout(form)
        root.addSpacing(8)

        btn_row = QHBoxLayout()
        btn_row.addStretch()

        cancel_btn = QPushButton(tr(self.lang, "cancel"))
        cancel_btn.setObjectName("navBtn")
        cancel_btn.clicked.connect(self.reject)

        save_btn = QPushButton(tr(self.lang, "save"))
        save_btn.setObjectName("primaryBtn")
        save_btn.clicked.connect(self.accept)

        btn_row.addWidget(cancel_btn)
        btn_row.addWidget(save_btn)
        root.addLayout(btn_row)

    def showEvent(self, event):
        super().showEvent(event)
        if not self.dark_applied:
            apply_dark_titlebar(self)
            self.dark_applied = True

    def browse_icon(self):
        path, _ = QFileDialog.getOpenFileName(
            self, tr(self.lang, "select_icon"), "", tr(self.lang, "images_filter")
        )
        if path:
            self.icon_in.setText(path)

    def get_values(self):
        return {
            "lang": self.lang_combo.currentData(),
            "app_icon": self.icon_in.text().strip()
        }


class ItemDialog(QDialog):
    def __init__(self, mode, lang="en", existing=None, prefill=None, parent=None):
        super().__init__(parent)
        self.mode = mode
        self.lang = lang
        self.existing = existing
        self.deleted = False
        self.dark_applied = False

        titles = {
            "pc": tr(lang, "edit_program" if existing else "new_program"),
            "series": tr(lang, "edit_series" if existing else "new_series"),
            "episode": tr(lang, "edit_episode" if existing else "new_episode")
        }
        self.setWindowTitle(titles[mode])
        self.setMinimumWidth(480)

        root = QVBoxLayout(self)
        root.setContentsMargins(22, 22, 22, 20)
        root.setSpacing(14)

        form = QFormLayout()
        form.setSpacing(12)

        data = existing or prefill or {}

        self.name_in = QLineEdit(data.get("name", ""))
        form.addRow(tr(lang, "name"), self.name_in)

        self.path_in = None
        self.args_in = None
        self.url_in = None
        self.seen_chk = None
        self.ask_cwd = bool(data.get("ask_cwd", False))
        self.btn_any_yes = None
        self.btn_any_no = None

        if mode == "pc":
            self.path_in = QLineEdit(data.get("path", ""))
            form.addRow(tr(lang, "file"), self.make_browse_row(self.path_in, self.browse_file))

            choice_box = QWidget()
            choice_box.setStyleSheet("background-color: transparent;")
            ch_lay = QHBoxLayout(choice_box)
            ch_lay.setContentsMargins(0, 0, 0, 0)
            ch_lay.setSpacing(10)

            self.btn_any_yes = QPushButton(tr(lang, "yes"))
            self.btn_any_yes.setCursor(Qt.PointingHandCursor)
            self.btn_any_yes.clicked.connect(lambda: self.set_ask_cwd(False))

            self.btn_any_no = QPushButton(tr(lang, "no"))
            self.btn_any_no.setCursor(Qt.PointingHandCursor)
            self.btn_any_no.clicked.connect(lambda: self.set_ask_cwd(True))

            ch_lay.addWidget(self.btn_any_yes)
            ch_lay.addWidget(self.btn_any_no)
            ch_lay.addStretch()
            self.update_choice_buttons()
            form.addRow(tr(lang, "any_dir"), choice_box)

            self.args_in = QLineEdit(data.get("args", ""))
            self.args_in.setPlaceholderText(tr(lang, "optional"))
            form.addRow(tr(lang, "args"), self.args_in)

        elif mode == "episode":
            self.url_in = QLineEdit(data.get("url", ""))
            form.addRow(tr(lang, "url"), self.url_in)

            if existing is not None:
                self.seen_chk = QCheckBox(tr(lang, "watched"))
                self.seen_chk.setChecked(bool(data.get("seen", False)))
                form.addRow(tr(lang, "status"), self.seen_chk)

        self.icon_in = QLineEdit(data.get("icon", ""))
        self.icon_in.setPlaceholderText(tr(lang, "optional"))
        form.addRow(tr(lang, "icon"), self.make_browse_row(self.icon_in, self.browse_image))

        root.addLayout(form)
        root.addSpacing(8)

        btn_row = QHBoxLayout()
        if existing is not None:
            del_btn = QPushButton(tr(lang, "delete"))
            del_btn.setObjectName("dangerBtn")
            del_btn.clicked.connect(self.on_delete)
            btn_row.addWidget(del_btn)

        btn_row.addStretch()

        cancel_btn = QPushButton(tr(lang, "cancel"))
        cancel_btn.setObjectName("navBtn")
        cancel_btn.clicked.connect(self.reject)

        save_btn = QPushButton(tr(lang, "save"))
        save_btn.setObjectName("primaryBtn")
        save_btn.clicked.connect(self.on_save)

        btn_row.addWidget(cancel_btn)
        btn_row.addWidget(save_btn)
        root.addLayout(btn_row)

    def showEvent(self, event):
        super().showEvent(event)
        if not self.dark_applied:
            apply_dark_titlebar(self)
            self.dark_applied = True

    def set_ask_cwd(self, ask):
        self.ask_cwd = ask
        self.update_choice_buttons()

    def update_choice_buttons(self):
        if self.btn_any_yes is None or self.btn_any_no is None:
            return
        self.btn_any_yes.setObjectName("choiceOff" if self.ask_cwd else "choiceOn")
        self.btn_any_no.setObjectName("choiceOn" if self.ask_cwd else "choiceOff")
        for b in (self.btn_any_yes, self.btn_any_no):
            b.style().unpolish(b)
            b.style().polish(b)

    def make_browse_row(self, line_edit, callback):
        box = QWidget()
        box.setStyleSheet("background-color: transparent;")
        h = QHBoxLayout(box)
        h.setContentsMargins(0, 0, 0, 0)
        h.setSpacing(8)
        btn = QPushButton(tr(self.lang, "browse"))
        btn.setObjectName("browseBtn")
        btn.clicked.connect(callback)
        h.addWidget(line_edit)
        h.addWidget(btn)
        return box

    def browse_file(self):
        path, _ = QFileDialog.getOpenFileName(
            self, tr(self.lang, "select_file"), "", tr(self.lang, "all_files")
        )
        if path:
            self.path_in.setText(path)
            if not self.name_in.text().strip():
                self.name_in.setText(os.path.splitext(os.path.basename(path))[0])

    def browse_image(self):
        path, _ = QFileDialog.getOpenFileName(
            self, tr(self.lang, "select_icon"), "", tr(self.lang, "images_filter")
        )
        if path:
            self.icon_in.setText(path)

    def on_delete(self):
        reply = QMessageBox.question(
            self,
            tr(self.lang, "confirm_delete_title"),
            tr(self.lang, "confirm_delete_msg"),
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            self.deleted = True
            self.accept()

    def on_save(self):
        if not self.name_in.text().strip():
            QMessageBox.warning(self, tr(self.lang, "missing_data"), tr(self.lang, "enter_name"))
            return
        if self.mode == "pc" and not self.path_in.text().strip():
            QMessageBox.warning(self, tr(self.lang, "missing_data"), tr(self.lang, "enter_path"))
            return
        if self.mode == "episode" and not self.url_in.text().strip():
            QMessageBox.warning(self, tr(self.lang, "missing_data"), tr(self.lang, "enter_url"))
            return
        self.accept()

    def get_result(self):
        res = {
            "name": self.name_in.text().strip(),
            "icon": self.icon_in.text().strip()
        }
        if self.mode == "pc":
            res["path"] = self.path_in.text().strip()
            res["ask_cwd"] = self.ask_cwd
            res["args"] = self.args_in.text().strip()
        elif self.mode == "episode":
            res["url"] = self.url_in.text().strip()
            if self.seen_chk is not None:
                res["seen"] = self.seen_chk.isChecked()
            else:
                res["seen"] = False
        return res


class DropPage(QWidget):
    file_dropped = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        self.setObjectName("pageRoot")
        self.setAcceptDrops(True)

    def dragEnterEvent(self, event):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()

    def dropEvent(self, event):
        urls = event.mimeData().urls()
        if urls:
            local = urls[0].toLocalFile()
            if local and os.path.isfile(local):
                self.file_dropped.emit(local)


class HubWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("QuickHub")
        self.setMinimumSize(860, 620)
        self.resize(1040, 700)

        self.db = load_data()
        self.current_series = None
        self.last_cols = 4
        self.dark_applied = False

        self.apply_saved_icon()

        self.stack = QStackedWidget()
        self.stack.setObjectName("pageRoot")
        self.setCentralWidget(self.stack)

        self.build_home_page()
        self.build_pc_page()
        self.build_web_page()
        self.build_episodes_page()

        self.apply_language()
        self.go_home()

    @property
    def lang(self):
        return self.db["settings"].get("lang", "en")

    def t(self, key, **kwargs):
        return tr(self.lang, key, **kwargs)

    def showEvent(self, event):
        super().showEvent(event)
        if not self.dark_applied:
            apply_dark_titlebar(self)
            self.dark_applied = True

    def apply_saved_icon(self):
        icon_path = self.db["settings"].get("app_icon", "")
        if icon_path and os.path.exists(icon_path):
            ico = QIcon(icon_path)
            self.setWindowIcon(ico)
            QApplication.instance().setWindowIcon(ico)
        else:
            empty = QIcon()
            self.setWindowIcon(empty)
            QApplication.instance().setWindowIcon(empty)

    def open_settings(self):
        dlg = SettingsDialog(self.db["settings"], parent=self)
        if dlg.exec_():
            vals = dlg.get_values()
            self.db["settings"]["lang"] = vals["lang"]
            self.db["settings"]["app_icon"] = vals["app_icon"]
            save_data(self.db)
            self.apply_saved_icon()
            self.apply_language()

    def apply_language(self):
        self.pc_hero.set_title(self.t("programs"))
        self.web_hero.set_title(self.t("series"))
        self.pc_back_btn.setText(self.t("back_home"))
        self.pc_title_lbl.setText(self.t("pc_programs"))
        self.pc_search.setPlaceholderText(self.t("search"))
        self.web_back_btn.setText(self.t("back_home"))
        self.web_title_lbl.setText(self.t("web_series"))
        self.web_search.setPlaceholderText(self.t("search"))
        self.ep_back_btn.setText(self.t("back_series"))
        self.next_btn.setText(self.t("next_ep"))
        self.reset_btn.setText(self.t("reset"))
        self.update_auto_btn()
        self.update_home_stats()

        idx = self.stack.currentIndex()
        if idx == 1:
            self.render_pc()
        elif idx == 2:
            self.render_web()
        elif idx == 3:
            self.render_episodes()

    def make_scroll_grid(self):
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        scroll.viewport().setObjectName("scrollViewport")
        holder = QWidget()
        holder.setObjectName("scrollHolder")
        grid = QGridLayout(holder)
        grid.setSpacing(18)
        grid.setContentsMargins(6, 6, 6, 20)
        grid.setAlignment(Qt.AlignTop | Qt.AlignLeft)
        scroll.setWidget(holder)
        return scroll, grid

    def build_home_page(self):
        page = QWidget()
        page.setObjectName("pageRoot")
        lay = QVBoxLayout(page)
        lay.setContentsMargins(28, 22, 28, 36)

        top_bar = QHBoxLayout()
        top_bar.addStretch()
        self.settings_btn = QPushButton("⚙")
        self.settings_btn.setObjectName("gearBtn")
        self.settings_btn.setFixedSize(40, 40)
        self.settings_btn.setCursor(Qt.PointingHandCursor)
        self.settings_btn.clicked.connect(self.open_settings)
        top_bar.addWidget(self.settings_btn)
        lay.addLayout(top_bar)

        title = QLabel("QuickHub")
        title.setFont(QFont("Segoe UI", 30, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)

        lay.addStretch()
        lay.addWidget(title)
        lay.addSpacing(34)

        cards_row = QHBoxLayout()
        cards_row.setSpacing(28)
        cards_row.setAlignment(Qt.AlignCenter)

        self.pc_hero = HeroCard("heroCardPc", "PC", "", "")
        self.pc_hero.clicked.connect(lambda: self.switch_page(1))

        self.web_hero = HeroCard("heroCardWeb", "WEB", "", "")
        self.web_hero.clicked.connect(lambda: self.switch_page(2))

        cards_row.addWidget(self.pc_hero)
        cards_row.addWidget(self.web_hero)
        lay.addLayout(cards_row)
        lay.addStretch()
        self.stack.addWidget(page)

    def build_pc_page(self):
        page = DropPage()
        page.file_dropped.connect(self.add_pc_from_drop)
        lay = QVBoxLayout(page)
        lay.setContentsMargins(28, 22, 28, 16)
        lay.setSpacing(18)

        bar = QHBoxLayout()
        self.pc_back_btn = QPushButton()
        self.pc_back_btn.setObjectName("navBtn")
        self.pc_back_btn.clicked.connect(self.go_home)

        self.pc_title_lbl = QLabel()
        self.pc_title_lbl.setFont(QFont("Segoe UI", 18, QFont.Bold))

        self.pc_search = QLineEdit()
        self.pc_search.setFixedWidth(250)
        self.pc_search.textChanged.connect(self.render_pc)

        bar.addWidget(self.pc_back_btn)
        bar.addSpacing(10)
        bar.addWidget(self.pc_title_lbl)
        bar.addStretch()
        bar.addWidget(self.pc_search)
        lay.addLayout(bar)

        scroll, self.pc_grid = self.make_scroll_grid()
        lay.addWidget(scroll)
        self.stack.addWidget(page)

    def build_web_page(self):
        page = QWidget()
        page.setObjectName("pageRoot")
        lay = QVBoxLayout(page)
        lay.setContentsMargins(28, 22, 28, 16)
        lay.setSpacing(18)

        bar = QHBoxLayout()
        self.web_back_btn = QPushButton()
        self.web_back_btn.setObjectName("navBtn")
        self.web_back_btn.clicked.connect(self.go_home)

        self.web_title_lbl = QLabel()
        self.web_title_lbl.setFont(QFont("Segoe UI", 18, QFont.Bold))

        self.web_search = QLineEdit()
        self.web_search.setFixedWidth(250)
        self.web_search.textChanged.connect(self.render_web)

        bar.addWidget(self.web_back_btn)
        bar.addSpacing(10)
        bar.addWidget(self.web_title_lbl)
        bar.addStretch()
        bar.addWidget(self.web_search)
        lay.addLayout(bar)

        scroll, self.web_grid = self.make_scroll_grid()
        lay.addWidget(scroll)
        self.stack.addWidget(page)

    def build_episodes_page(self):
        page = QWidget()
        page.setObjectName("pageRoot")
        lay = QVBoxLayout(page)
        lay.setContentsMargins(28, 22, 28, 16)
        lay.setSpacing(18)

        bar = QHBoxLayout()
        self.ep_back_btn = QPushButton()
        self.ep_back_btn.setObjectName("navBtn")
        self.ep_back_btn.clicked.connect(lambda: self.switch_page(2))

        self.ep_title = QLabel("")
        self.ep_title.setFont(QFont("Segoe UI", 18, QFont.Bold))

        self.ep_progress_lbl = QLabel("")
        self.ep_progress_lbl.setStyleSheet("color: #8b949e; font-size: 13px;")

        self.next_btn = QPushButton()
        self.next_btn.setObjectName("accentBtn")
        self.next_btn.clicked.connect(self.play_next_episode)

        self.auto_btn = QPushButton()
        self.auto_btn.clicked.connect(self.toggle_auto_mark)

        self.reset_btn = QPushButton()
        self.reset_btn.setObjectName("dangerBtn")
        self.reset_btn.clicked.connect(self.reset_series)

        bar.addWidget(self.ep_back_btn)
        bar.addSpacing(10)
        bar.addWidget(self.ep_title)
        bar.addSpacing(8)
        bar.addWidget(self.ep_progress_lbl)
        bar.addStretch()
        bar.addWidget(self.next_btn)
        bar.addWidget(self.auto_btn)
        bar.addWidget(self.reset_btn)
        lay.addLayout(bar)

        scroll, self.ep_grid = self.make_scroll_grid()
        lay.addWidget(scroll)
        self.stack.addWidget(page)

    def update_auto_btn(self):
        enabled = self.db["settings"].get("auto_mark", True)
        if enabled:
            self.auto_btn.setText(self.t("auto_mark_on"))
            self.auto_btn.setObjectName("toggleOn")
        else:
            self.auto_btn.setText(self.t("auto_mark_off"))
            self.auto_btn.setObjectName("toggleOff")
        self.auto_btn.style().unpolish(self.auto_btn)
        self.auto_btn.style().polish(self.auto_btn)

    def update_home_stats(self):
        pc_count = len(self.db["pc"])
        series_count = len(self.db["web"])
        total_eps = sum(len(s.get("episodes", [])) for s in self.db["web"])
        done_eps = sum(sum(1 for e in s.get("episodes", []) if e.get("seen")) for s in self.db["web"])

        self.pc_hero.set_subtitle(self.t("pc_count", count=pc_count))
        self.web_hero.set_subtitle(self.t("web_count", series=series_count, done=done_eps, total=total_eps))

    def go_home(self):
        self.update_home_stats()
        self.stack.setCurrentIndex(0)

    def switch_page(self, idx):
        self.stack.setCurrentIndex(idx)
        if idx == 1:
            self.render_pc()
        elif idx == 2:
            self.render_web()
        elif idx == 3:
            self.update_auto_btn()
            self.render_episodes()

    def calc_columns(self):
        return max(1, (self.width() - 70) // 196)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        cols = self.calc_columns()
        if cols != self.last_cols:
            self.last_cols = cols
            idx = self.stack.currentIndex()
            if idx == 1:
                self.render_pc()
            elif idx == 2:
                self.render_web()
            elif idx == 3:
                self.render_episodes()

    def clear_grid(self, grid):
        while grid.count():
            item = grid.takeAt(0)
            w = item.widget()
            if w:
                w.deleteLater()

    def fill_grid(self, grid, items, mode, on_left, on_edit, on_add, add_label, on_seen=None):
        self.clear_grid(grid)
        cols = self.calc_columns()
        row, col = 0, 0
        for item in items:
            card = TileCard(item, mode=mode, lang=self.lang)
            card.left_clicked.connect(on_left)
            card.edit_requested.connect(on_edit)
            if on_seen:
                card.seen_toggled.connect(on_seen)
            grid.addWidget(card, row, col)
            col += 1
            if col >= cols:
                col = 0
                row += 1

        add_card = AddCard(add_label)
        add_card.clicked.connect(on_add)
        grid.addWidget(add_card, row, col)

    def render_pc(self):
        q = self.pc_search.text().strip().lower()
        items = [
            x for x in self.db["pc"]
            if not q or q in x.get("name", "").lower() or q in x.get("path", "").lower()
        ]
        self.fill_grid(
            self.pc_grid, items, "pc",
            self.run_pc, self.edit_pc, self.add_pc, self.t("new_program")
        )

    def run_pc(self, item):
        path = item.get("path", "").strip()
        args = item.get("args", "").strip()

        if item.get("ask_cwd", False):
            start_dir = item.get("last_cwd", "")
            if not start_dir or not os.path.isdir(start_dir):
                start_dir = os.path.dirname(os.path.abspath(path)) if os.path.exists(path) else ""
            cwd = QFileDialog.getExistingDirectory(
                self, self.t("run_dir_title", name=item.get("name", "Program")), start_dir
            )
            if not cwd:
                return
            item["last_cwd"] = cwd
            save_data(self.db)
        else:
            cwd = os.path.dirname(os.path.abspath(path)) if os.path.exists(path) else None

        try:
            launch_file(path, cwd, args, lang=self.lang)
        except Exception as e:
            QMessageBox.critical(self, self.t("launch_error"), str(e))

    def add_pc(self):
        dlg = ItemDialog("pc", lang=self.lang, parent=self)
        if dlg.exec_():
            self.db["pc"].append(dlg.get_result())
            save_data(self.db)
            self.render_pc()

    def add_pc_from_drop(self, file_path):
        prefill = {
            "name": os.path.splitext(os.path.basename(file_path))[0],
            "path": file_path,
            "ask_cwd": False
        }
        dlg = ItemDialog("pc", lang=self.lang, prefill=prefill, parent=self)
        if dlg.exec_():
            self.db["pc"].append(dlg.get_result())
            save_data(self.db)
            self.render_pc()

    def edit_pc(self, item):
        dlg = ItemDialog("pc", lang=self.lang, existing=item, parent=self)
        if dlg.exec_():
            if dlg.deleted:
                self.db["pc"].remove(item)
            else:
                item.update(dlg.get_result())
            save_data(self.db)
            self.render_pc()

    def render_web(self):
        q = self.web_search.text().strip().lower()
        items = [
            x for x in self.db["web"]
            if not q or q in x.get("name", "").lower()
        ]
        self.fill_grid(
            self.web_grid, items, "series",
            self.open_series, self.edit_series, self.add_series, self.t("new_series")
        )

    def open_series(self, item):
        self.current_series = item
        self.ep_title.setText(item.get("name", ""))
        self.switch_page(3)

    def add_series(self):
        dlg = ItemDialog("series", lang=self.lang, parent=self)
        if dlg.exec_():
            new_series = dlg.get_result()
            new_series["episodes"] = []
            self.db["web"].append(new_series)
            save_data(self.db)
            self.render_web()

    def edit_series(self, item):
        dlg = ItemDialog("series", lang=self.lang, existing=item, parent=self)
        if dlg.exec_():
            if dlg.deleted:
                self.db["web"].remove(item)
            else:
                item.update(dlg.get_result())
            save_data(self.db)
            self.render_web()

    def render_episodes(self):
        if self.current_series is None:
            return
        eps = self.current_series.get("episodes", [])
        done = sum(1 for e in eps if e.get("seen"))
        self.ep_progress_lbl.setText(f"({done}/{len(eps)})")
        self.fill_grid(
            self.ep_grid, eps, "episode",
            self.run_episode, self.edit_episode, self.add_episode,
            self.t("new_episode"), on_seen=self.toggle_episode_seen
        )

    def run_episode(self, item):
        if self.db["settings"].get("auto_mark", True) and not item.get("seen"):
            item["seen"] = True
            save_data(self.db)
            self.render_episodes()
        url = item.get("url", "").strip()
        if url:
            webbrowser.open(url)

    def toggle_episode_seen(self, item):
        item["seen"] = not item.get("seen", False)
        save_data(self.db)
        self.render_episodes()

    def play_next_episode(self):
        if self.current_series is None:
            return
        for ep in self.current_series.get("episodes", []):
            if not ep.get("seen"):
                self.run_episode(ep)
                return
        QMessageBox.information(self, self.t("done_title"), self.t("all_watched_msg"))

    def toggle_auto_mark(self):
        cur = self.db["settings"].get("auto_mark", True)
        self.db["settings"]["auto_mark"] = not cur
        save_data(self.db)
        self.update_auto_btn()

    def reset_series(self):
        if self.current_series is None:
            return
        reply = QMessageBox.question(
            self,
            self.t("reset_title"),
            self.t("reset_msg"),
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            for ep in self.current_series.get("episodes", []):
                ep["seen"] = False
            save_data(self.db)
            self.render_episodes()

    def add_episode(self):
        if self.current_series is None:
            return
        dlg = ItemDialog("episode", lang=self.lang, parent=self)
        if dlg.exec_():
            self.current_series["episodes"].append(dlg.get_result())
            save_data(self.db)
            self.render_episodes()

    def edit_episode(self, item):
        if self.current_series is None:
            return
        dlg = ItemDialog("episode", lang=self.lang, existing=item, parent=self)
        if dlg.exec_():
            if dlg.deleted:
                self.current_series["episodes"].remove(item)
            else:
                item.update(dlg.get_result())
            save_data(self.db)
            self.render_episodes()


if __name__ == "__main__":
    if sys.platform == "win32":
        try:
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("quickhub.desktop.app")
        except Exception:
            pass
    app = QApplication(sys.argv)
    apply_dark_palette(app)
    app.setStyleSheet(STYLESHEET)
    window = HubWindow()
    window.show()
    sys.exit(app.exec_())