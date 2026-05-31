import os
os.environ["QT_ENABLE_HIGHDPI_SCALING"] = "1"

VERSION = "2.1"

import sys
import time
import subprocess
import pyautogui
import pyperclip
import pygetwindow as gw

from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLineEdit,
    QPushButton, QListWidget, QLabel, QGridLayout, QScrollArea,
    QMessageBox, QSizePolicy, QInputDialog, QCheckBox, QComboBox
)

from PyQt6.QtCore import Qt, QTimer, QSignalBlocker
from PyQt6.QtGui import QCursor

FILE_HOMES = "homes.txt"
FILE_QUICK = "quick_access.txt"

def load_file(path):
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]

def save_file(path, data):
    with open(path, "w", encoding="utf-8") as f:
        for item in data:
            f.write(item + "\n")

def ensure_file_exists(path):
    if not os.path.exists(path):
        with open(path, "w", encoding="utf-8"):
            pass

def open_file_in_default_app(path):
    ensure_file_exists(path)
    full_path = os.path.abspath(path)

    try:
        os.startfile(full_path)  # Windows
    except AttributeError:
        if sys.platform == "darwin":
            subprocess.Popen(["open", full_path])
        else:
            subprocess.Popen(["xdg-open", full_path])

def find_minecraft_window():
    for w in gw.getAllWindows():
        if w.title.startswith("Minecraft*"):
            return w
    return None

def focus_minecraft():
    win = find_minecraft_window()
    if win:
        try:
            win.minimize()
            win.restore()
            win.activate()
            time.sleep(0.2)
            return True
        except Exception:
            return False
    return False

def send_to_minecraft(text):
    if not focus_minecraft():
        return

    pyautogui.press("esc")
    time.sleep(0.1)

    pyautogui.press("t")
    time.sleep(0.1)

    pyperclip.copy(text)
    pyautogui.hotkey("ctrl", "v")
    time.sleep(0.1)

    pyautogui.press("enter")

class SettingsWindow(QWidget):
    def __init__(self, app_ref):
        super().__init__()
        self.app_ref = app_ref

        self.setWindowTitle("Settings")
        self.setWindowFlag(Qt.WindowType.WindowStaysOnTopHint)

        self.setStyleSheet("""
            QWidget {
                background-color: #1e1e1e;
                color: #ffffff;
                font-size: 12px;
            }
            QPushButton {
                background-color: #2b2b2b;
                border: 1px solid #444;
                padding: 6px;
                border-radius: 6px;
            }
            QPushButton:hover {
                background-color: #3a3a3a;
            }
            QCheckBox {
                padding: 4px;
            }
        """)

        
        layout = QVBoxLayout()
        layout.setSpacing(10)


        self.open_homes_btn = QPushButton("Open homes.txt")
        self.open_homes_btn.clicked.connect(lambda: open_file_in_default_app(FILE_HOMES))

        self.open_quick_btn = QPushButton("Open quick_access.txt")
        self.open_quick_btn.clicked.connect(lambda: open_file_in_default_app(FILE_QUICK))

        self.small_mode_chk = QCheckBox("Small Mode")
        self.small_mode_chk.stateChanged.connect(self.on_small_mode_changed)

        self.tp_small_mode_chk = QCheckBox("TP Small Mode")
        self.tp_small_mode_chk.stateChanged.connect(self.on_tp_small_mode_changed)

        # ✅ Section visibility toggles
        self.section1_chk = QCheckBox("Show Section 1 - Home Creation")
        self.section1_chk.setChecked(True)
        self.section1_chk.stateChanged.connect(self.on_section1_changed)

        self.section2_chk = QCheckBox("Show Section 2 - Search")
        self.section2_chk.setChecked(True)
        self.section2_chk.stateChanged.connect(self.on_section2_changed)

        self.section3_chk = QCheckBox("Show Section 3 - Quick Access")
        self.section3_chk.setChecked(True)
        self.section3_chk.stateChanged.connect(self.on_section3_changed)

        self.section4_chk = QCheckBox("Show Section 4 - HOME TP")
        self.section4_chk.setChecked(True)
        self.section4_chk.stateChanged.connect(self.on_section4_changed)

        layout.addWidget(self.open_homes_btn)
        layout.addWidget(self.open_quick_btn)
        layout.addWidget(self.small_mode_chk)
        layout.addWidget(self.tp_small_mode_chk)

        layout.addWidget(self.section1_chk)
        layout.addWidget(self.section2_chk)
        layout.addWidget(self.section3_chk)
        layout.addWidget(self.section4_chk)

        self.setLayout(layout)
        self.resize(280, 320)

    def on_small_mode_changed(self, state):
        enabled = state == Qt.CheckState.Checked.value
        self.app_ref.set_small_mode(enabled)

    def on_tp_small_mode_changed(self, state):
        enabled = state == Qt.CheckState.Checked.value
        self.app_ref.set_tp_small_mode(enabled)

    def on_section1_changed(self, state):
        enabled = state == Qt.CheckState.Checked.value
        self.app_ref.set_section_visibility(1, enabled)

    def on_section2_changed(self, state):
        enabled = state == Qt.CheckState.Checked.value
        self.app_ref.set_section_visibility(2, enabled)

    def on_section3_changed(self, state):
        enabled = state == Qt.CheckState.Checked.value
        self.app_ref.set_section_visibility(3, enabled)

    def on_section4_changed(self, state):
        enabled = state == Qt.CheckState.Checked.value
        self.app_ref.set_section_visibility(4, enabled)

class SmallModeWindow(QWidget):
    def __init__(self, app_ref):
        super().__init__()
        self.app_ref = app_ref

        self.title_bar_visible = True

        self.setWindowTitle("Home Manager - Small Mode")
        self.setWindowFlag(Qt.WindowType.WindowStaysOnTopHint)

        self.setStyleSheet("""
            QWidget {
                background-color: #1e1e1e;
                color: #ffffff;
                font-size: 12px;
            }
            QPushButton {
                background-color: #2b2b2b;
                border: 1px solid #444;
                padding: 6px;
                border-radius: 6px;
            }
            QPushButton:hover {
                background-color: #3a3a3a;
            }
            QLineEdit {
                background-color: #2b2b2b;
                border: 1px solid #444;
                padding: 5px;
                border-radius: 5px;
            }
            QCheckBox {
                padding: 4px;
            }
        """)

        
        layout = QVBoxLayout()
        layout.setSpacing(10)

        row = QHBoxLayout()

        self.prefix_combo = QComboBox()
        self.prefix_combo.addItems(["home", "warp", "command", "custom"])
        
        self.prefix_combo.setFixedWidth(100)
        self.prefix_combo.currentTextChanged.connect(self.on_prefix_mode_changed)
        self.prefix_combo.currentTextChanged.connect(self.on_inputs_changed)

        self.prefix_custom = QLineEdit()
        self.prefix_custom.setPlaceholderText("Custom Prefix")
        
        self.prefix_custom.setFixedWidth(100)
        self.prefix_custom.setVisible(False)
        self.prefix_custom.textChanged.connect(self.on_inputs_changed)

        self.home_name = QLineEdit()
        self.home_name.setPlaceholderText("Home Name")
        
        self.home_name.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Preferred
        )
        self.home_name.textChanged.connect(self.on_inputs_changed)
        self.home_name.returnPressed.connect(self.create_home)
        
        self.number = QLineEdit("1")
        
        self.number.setReadOnly(False)
        self.number.setFixedWidth(40)
        self.number.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.auto_send_chk = QCheckBox("Auto Send")
        
        self.auto_send_chk.setChecked(True)
        self.auto_send_chk.stateChanged.connect(self.on_auto_send_changed)

        self.save_btn = QPushButton("Save")
        
        self.save_btn.clicked.connect(self.create_home)
        self.save_btn.setFixedWidth(80)

        self.settings_btn = QPushButton("⚙")
        self.settings_btn.setFixedWidth(40)
        self.settings_btn.clicked.connect(self.app_ref.open_settings)

        row.addWidget(self.prefix_combo)
        row.addWidget(self.prefix_custom)

        row.addWidget(self.home_name)
        row.addWidget(self.number)
        row.addWidget(self.auto_send_chk)
        row.addWidget(self.save_btn)
        row.addWidget(self.settings_btn)

        layout.addLayout(row)

        self.setLayout(layout)

        self.adjustSize()
        self.setFixedHeight(self.height())

        QTimer.singleShot(0, lambda: self.home_name.setFocus())

        # ✅ Start tracking mouse position
        self.mouse_timer = QTimer(self)
        self.mouse_timer.timeout.connect(self.check_mouse_position)
        self.mouse_timer.start(150)
        self.enter_delay_timer = QTimer(self)
        self.enter_delay_timer.setSingleShot(True)
        self.enter_delay_timer.timeout.connect(lambda: self.set_title_bar_visible(True))
    # ---------------- Mouse detection ----------------
    def check_mouse_position(self):
        if not self.isVisible():
            return

        inside = self.frameGeometry().contains(QCursor.pos())

        if inside:
            if not self.title_bar_visible:
                # start delayed show
                if not self.enter_delay_timer.isActive():
                    self.enter_delay_timer.start(5000)  # delay in ms
        else:
            # cancel pending show + hide immediately
            self.enter_delay_timer.stop()

            if self.title_bar_visible:
                self.set_title_bar_visible(False)

    def set_title_bar_visible(self, visible):
        if self.title_bar_visible == visible:
            return

        self.title_bar_visible = visible

        geom = self.geometry()

        self.hide()

        flags = Qt.WindowType.Window | Qt.WindowType.WindowStaysOnTopHint
        if not visible:
            flags |= Qt.WindowType.FramelessWindowHint

        self.setWindowFlags(flags)
        self.show()
        self.setGeometry(geom)
        self.raise_()

    def enterEvent(self, event):
        if not self.title_bar_visible:
            self.enter_delay_timer.start(5000)
        super().enterEvent(event)

    # ---------------- Existing logic ----------------
    def apply_prefix_ui_state(self):
        choice = self.prefix_combo.currentText()

        is_custom = choice == "custom"
        self.prefix_custom.setVisible(is_custom)

        if choice == "home":
            self.home_name.setPlaceholderText("Home Name (e.g. iron)")
        elif choice == "warp":
            self.home_name.setPlaceholderText("Warp Name (e.g. xp)")
        elif choice == "command":
            self.home_name.setPlaceholderText("Command (e.g. /vote)")
        elif choice == "custom":
            self.home_name.setPlaceholderText("Custom Name")

        if choice == "command":
            if not self.home_name.text().startswith("/"):
                self.home_name.setText("/")
        else:
            if self.home_name.text() == "/":
                self.home_name.clear()

        disable_number = choice in ["warp", "command"]

        if disable_number:
            self.number.clear()
            self.number.setEnabled(False)
        else:
            self.number.setEnabled(True)
    def on_prefix_mode_changed(self):
        self.apply_prefix_ui_state()
        self.app_ref.sync_small_to_main_inputs()
        self.app_ref.apply_prefix_ui_state()
        self.app_ref.update_number_labels()
        
    def on_inputs_changed(self):
        self.app_ref.sync_small_to_main_inputs()
        self.app_ref.update_number_labels()

    def on_auto_send_changed(self, state):
        enabled = state == Qt.CheckState.Checked.value
        self.app_ref.set_auto_send(enabled)

    def create_home(self):
        self.app_ref.create_home_from_fields(
            self.app_ref.get_selected_prefix(True),
            self.home_name.text().strip(),
            self.number.text().strip()
        )

    def closeEvent(self, event):
        self.app_ref.set_small_mode(False)
        event.ignore()

class TpSmallModeWindow(QWidget):
    def __init__(self, app_ref):
        super().__init__()
        self.app_ref = app_ref
        self.title_bar_visible = True

        self.setWindowTitle("Home Manager - TP Small Mode")
        self.setWindowFlag(Qt.WindowType.WindowStaysOnTopHint)

        self.setStyleSheet("""
            QWidget {
                background-color: #1e1e1e;
                color: #ffffff;
                font-size: 12px;
            }
            QPushButton {
                background-color: #2b2b2b;
                border: 1px solid #444;
                padding: 6px;
                border-radius: 6px;
            }
            QPushButton:hover {
                background-color: #3a3a3a;
            }
            QLineEdit {
                background-color: #2b2b2b;
                border: 1px solid #444;
                padding: 5px;
                border-radius: 5px;
            }
        """)

        
        layout = QVBoxLayout()
        layout.setSpacing(10)

        row = QHBoxLayout()

        self.tp_base = QLineEdit()
        self.tp_base.setPlaceholderText("tree or tree_ (without the number)")

        self.tp_base.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Preferred
        )
        self.tp_base.textChanged.connect(self.on_inputs_changed)

        self.tp_number = QLineEdit("1")
        self.tp_number.setFixedWidth(50)
        self.tp_number.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.tp_number.textChanged.connect(self.on_inputs_changed)

        self.tp_btn = QPushButton("TP")
        self.tp_btn.setFixedWidth(70)
        self.tp_btn.clicked.connect(self.tp_current)

        self.prev_btn = QPushButton("Prev")
        self.prev_btn.setFixedWidth(70)
        self.prev_btn.clicked.connect(self.tp_prev)

        self.next_btn = QPushButton("Next")
        self.next_btn.setFixedWidth(70)
        self.next_btn.clicked.connect(self.tp_next)

        self.load_btn = QPushButton("Load")
        self.load_btn.setFixedWidth(70)
        self.load_btn.clicked.connect(self.app_ref.tp_load_selected)

        self.settings_btn = QPushButton("⚙")
        self.settings_btn.setFixedWidth(40)
        self.settings_btn.clicked.connect(self.app_ref.open_settings)

        self.del_btn = QPushButton("Del")
        self.del_btn.setFixedWidth(60)
        self.del_btn.clicked.connect(self.app_ref.tp_delete_current)
        self.del_btn.setStyleSheet("background-color:#5a1f1f;")

        row.addWidget(self.tp_base)
        row.addWidget(self.tp_number)
        row.addWidget(self.tp_btn)
        row.addWidget(self.prev_btn)
        row.addWidget(self.next_btn)
        row.addWidget(self.load_btn)
        row.addWidget(self.settings_btn)
        row.addWidget(self.del_btn)

        layout.addLayout(row)
        self.setLayout(layout)

        self.adjustSize()
        self.setFixedHeight(self.height())

        QTimer.singleShot(0, lambda: self.tp_base.setFocus())

        self.mouse_timer = QTimer(self)
        self.mouse_timer.timeout.connect(self.check_mouse_position)
        self.mouse_timer.start(150)

        self.enter_delay_timer = QTimer(self)
        self.enter_delay_timer.setSingleShot(True)
        self.enter_delay_timer.timeout.connect(lambda: self.set_title_bar_visible(True))

    def check_mouse_position(self):
        if not self.isVisible():
            return

        inside = self.frameGeometry().contains(QCursor.pos())

        if inside:
            if not self.title_bar_visible:
                if not self.enter_delay_timer.isActive():
                    self.enter_delay_timer.start(5000)
        else:
            self.enter_delay_timer.stop()
            if self.title_bar_visible:
                self.set_title_bar_visible(False)

    def set_title_bar_visible(self, visible):
        if self.title_bar_visible == visible:
            return

        self.title_bar_visible = visible
        geom = self.geometry()

        self.hide()

        flags = Qt.WindowType.Window | Qt.WindowType.WindowStaysOnTopHint
        if not visible:
            flags |= Qt.WindowType.FramelessWindowHint

        self.setWindowFlags(flags)
        self.show()
        self.setGeometry(geom)
        self.raise_()

    def enterEvent(self, event):
        if not self.title_bar_visible:
            self.enter_delay_timer.start(5000)
        super().enterEvent(event)

    def on_inputs_changed(self):
        self.app_ref.sync_tp_small_to_main()


    def tp_current(self):
        self.app_ref.tp_send_current()
        
    def tp_prev(self):
        self.app_ref.tp_prev()
        
    def tp_next(self):
        self.app_ref.tp_next()

    def closeEvent(self, event):
        self.app_ref.set_tp_small_mode(False)
        event.ignore()

class App(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle(f"Home Manager v{VERSION}")
        self.setWindowFlag(Qt.WindowType.WindowStaysOnTopHint)

        self.homes = load_file(FILE_HOMES)
        self.quick = load_file(FILE_QUICK)
        
        ensure_file_exists(FILE_HOMES)
        ensure_file_exists(FILE_QUICK)

        self.settings_window = None
        self.small_window = None
        self.tp_small_window = None

        self.init_ui()
        self.refresh_grid()
        self.refresh_search()
        self.update_number_labels()

    def init_ui(self):
        self.setStyleSheet("""
            QWidget {
                background-color: #1e1e1e;
                color: #ffffff;
                font-size: 12px;
            }
            QPushButton {
                background-color: #2b2b2b;
                border: 1px solid #444;
                padding: 6px;
                border-radius: 6px;
            }
            QPushButton:hover {
                background-color: #3a3a3a;
            }
            QLineEdit {
                background-color: #2b2b2b;
                border: 1px solid #444;
                padding: 5px;
                border-radius: 5px;
            }
            QListWidget {
                background-color: #2b2b2b;
                border: 1px solid #444;
            }
            QCheckBox {
                padding: 4px;
            }
        """)

        
        layout = QVBoxLayout()
        layout.setSpacing(10)


        # ---------------- Section 1 ----------------
        self.section1_widget = QWidget()
        section1_layout = QVBoxLayout(self.section1_widget)

        self.section1_header = QPushButton("▼ Section 1 - Home Creation")
        self.section1_header.setToolTip("Click to expand or collapse this section")
        self.section1_header.setCheckable(True)
        self.section1_header.setChecked(True)
        self.section1_header.clicked.connect(self.toggle_section1)

        section1_layout.addWidget(self.section1_header)

        row = QHBoxLayout()

        self.prefix_combo = QComboBox()
        self.prefix_combo.addItems(["home", "warp", "command", "custom"])
        self.prefix_combo.setToolTip("Choose type: home, warp, command, or custom prefix")
        self.prefix_combo.setFixedWidth(100)
        self.prefix_combo.currentTextChanged.connect(self.on_prefix_mode_changed)
        self.prefix_combo.currentTextChanged.connect(self.on_main_inputs_changed)

        self.prefix_custom = QLineEdit()
        self.prefix_custom.setPlaceholderText("Custom Prefix")
        self.prefix_custom.setToolTip("Enter your custom prefix here")
        self.prefix_custom.setFixedWidth(100)
        self.prefix_custom.setVisible(False)
        self.prefix_custom.textChanged.connect(self.on_main_inputs_changed)

        self.home_name = QLineEdit()
        self.home_name.setFocus()
        self.home_name.setPlaceholderText("Home Name")
        self.home_name.setToolTip("Main name for the home (e.g. iron, tree, base)")
        self.home_name.textChanged.connect(self.on_main_inputs_changed)
        self.home_name.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Preferred
        )
        self.home_name.returnPressed.connect(self.create_home)

        self.number = QLineEdit("1")
        self.number.setToolTip("Number suffix for the home")
        self.number.setReadOnly(False)
        self.number.setFixedWidth(40)
        self.number.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.auto_send_chk = QCheckBox("Auto Send")
        self.auto_send_chk.setToolTip("Automatically send command to Minecraft")
        self.auto_send_chk.setChecked(True)
        self.auto_send_chk.stateChanged.connect(self.on_main_auto_send_changed)

        self.save_btn = QPushButton("Save")
        self.save_btn.setToolTip("Create and save the home")
        self.save_btn.clicked.connect(self.create_home)
        self.save_btn.setFixedWidth(80)

        row.addWidget(self.prefix_combo)
        row.addWidget(self.prefix_custom)
        row.addWidget(self.home_name)
        row.addWidget(self.number)
        row.addWidget(self.auto_send_chk)
        row.addWidget(self.save_btn)

        self.section1_content = QWidget()
        content_layout = QVBoxLayout(self.section1_content)
        content_layout.addLayout(row)

        section1_layout.addWidget(self.section1_content)

        layout.addWidget(self.section1_widget)
        layout.addSpacing(6)

        # ---------------- Section 2 ----------------
        self.section2_widget = QWidget()
        section2_layout = QVBoxLayout(self.section2_widget)

        self.section2_header = QPushButton("▼ Section 2 - Search")
        self.section2_header.setToolTip("Click to expand or collapse this section")
        self.section2_header.setCheckable(True)
        self.section2_header.setChecked(True)
        self.section2_header.clicked.connect(self.toggle_section2)

        section2_layout.addWidget(self.section2_header)

        
        self.search = QLineEdit()
        self.search.setPlaceholderText("Search")
        self.search.setToolTip("Search through saved homes \ warps \ commands")
        self.search.textChanged.connect(self.refresh_search)

        self.search_list = QListWidget()
        self.search_list.itemClicked.connect(self.search_clicked)
        self.search_list.setToolTip("Left click to execute, right click to select")
        btn_row = QHBoxLayout()

        self.quick_save_btn = QPushButton("Save Quick Access")
        self.quick_save_btn.setToolTip("Add selected home to Quick Access")
        self.quick_save_btn.clicked.connect(self.save_quick)

        self.delete_home_btn = QPushButton("Delete Selected Item")
        self.delete_home_btn.setToolTip("Delete selected home \ Also Deletes in Minecraft and Quick Access")
        self.delete_home_btn.clicked.connect(self.delete_selected_home)

        btn_row.addWidget(self.quick_save_btn)
        btn_row.addWidget(self.delete_home_btn)

        self.section2_content = QWidget()
        content_layout = QVBoxLayout(self.section2_content)

        content_layout.addWidget(self.search)
        info_label = QLabel("⚠️ Right Click to Select Item in List          |          Left Click to Execute Item in List ⚠️")
        info_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        content_layout.addWidget(info_label)
        content_layout.addWidget(self.search_list)
        content_layout.addLayout(btn_row)

        section2_layout.addWidget(self.section2_content)
        
        layout.addWidget(self.section2_widget)
        layout.addSpacing(6)

        # ---------------- Section 3 ----------------
        self.section3_widget = QWidget()
        section3_layout = QVBoxLayout(self.section3_widget)
        
        self.section3_header = QPushButton("▼ Section 3 - Quick Access")
        self.section3_header.setToolTip("Click to expand or collapse this section")
        self.section3_header.setCheckable(True)
        self.section3_header.setChecked(True)
        self.section3_header.clicked.connect(self.toggle_section3)

        section3_layout.addWidget(self.section3_header)

        self.section3_content = QWidget()
        content_layout = QVBoxLayout(self.section3_content)

        top_row = QHBoxLayout()

        info_label = QLabel("Left Click = Execute | Right Click = Remove")
        info_label.setAlignment(Qt.AlignmentFlag.AlignLeft)

        self.add_btn = QPushButton("Add Custom BTN")
        self.add_btn.setToolTip("Add a custom command or home to Quick Access")
        self.add_btn.setFixedWidth(130)
        self.add_btn.clicked.connect(self.add_quick)

        top_row.addWidget(info_label)
        top_row.addStretch()
        top_row.addWidget(self.add_btn)

        content_layout.addLayout(top_row)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)

        self.grid_widget = QWidget()
        self.grid = QGridLayout()
        self.grid_widget.setLayout(self.grid)

        scroll.setWidget(self.grid_widget)
        content_layout.addWidget(scroll)

        section3_layout.addWidget(self.section3_content)

        layout.addWidget(self.section3_widget)
        layout.addSpacing(6)

        # ---------------- Section 4 ----------------
        self.section4_widget = QWidget()
        section4_layout = QVBoxLayout(self.section4_widget)

        self.section4_header = QPushButton("▼ Section 4 - HOME TP")
        self.section4_header.setToolTip("Click to expand or collapse this section")
        self.section4_header.setCheckable(True)
        self.section4_header.setChecked(True)
        self.section4_header.clicked.connect(self.toggle_section4)

        section4_layout.addWidget(self.section4_header)
        self.section4_content = QWidget()
        content_layout = QVBoxLayout(self.section4_content)

        tp_row = QHBoxLayout()

        self.tp_base = QLineEdit()
        self.tp_base.setPlaceholderText("home_tree_")
        self.tp_base.setToolTip("Base name (e.g. tree or tree_)")
        self.tp_base.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Preferred
        )
        self.tp_base.textChanged.connect(self.sync_main_to_tp_small)

        self.tp_number = QLineEdit("1")
        self.tp_number.setToolTip("Number to append to base")
        self.tp_number.setFixedWidth(50)
        self.tp_number.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.tp_number.textChanged.connect(self.sync_main_to_tp_small)

        self.tp_load_btn = QPushButton("Load Selected")
        self.tp_load_btn.setToolTip("Load selected home in list into TP fields")
        self.tp_load_btn.clicked.connect(self.tp_load_selected)

        self.tp_btn = QPushButton("TP")
        self.tp_btn.setToolTip("Teleport to this home")
        self.tp_btn.setFixedWidth(70)
        self.tp_btn.clicked.connect(self.tp_send_current)

        self.tp_prev_btn = QPushButton("<")
        self.tp_prev_btn.setToolTip("Go to previous existing home")
        self.tp_prev_btn.setFixedWidth(70)
        self.tp_prev_btn.clicked.connect(self.tp_prev)

        self.tp_next_btn = QPushButton(">")
        self.tp_next_btn.setToolTip("Go to next existing home")
        self.tp_next_btn.setFixedWidth(70)
        self.tp_next_btn.clicked.connect(self.tp_next)

        self.tp_delete_btn = QPushButton("Del")
        self.tp_delete_btn.setToolTip("Delete this home \ Also Deletes in Minecraft and Quick Access")
        self.tp_delete_btn.setFixedWidth(60)
        self.tp_delete_btn.clicked.connect(self.tp_delete_current)
        self.tp_delete_btn.setStyleSheet("background-color:#5a1f1f;")

        tp_row.addWidget(self.tp_base)
        tp_row.addWidget(self.tp_number)
        tp_row.addWidget(self.tp_load_btn)
        tp_row.addWidget(self.tp_btn)
        tp_row.addWidget(self.tp_prev_btn)
        tp_row.addWidget(self.tp_next_btn)
        tp_row.addWidget(self.tp_delete_btn)

        content_layout.addLayout(tp_row)
        section4_layout.addWidget(self.section4_content)


        layout.addWidget(self.section4_widget)
        layout.addSpacing(6)
        
        # ---------------- Settings Row ----------------
        settings_row = QHBoxLayout()

        self.settings_btn = QPushButton("⚙")
        self.settings_btn.setFixedWidth(40)
        self.settings_btn.setToolTip("Settings")
        self.settings_btn.clicked.connect(self.open_settings)

        settings_row.addStretch()
        settings_row.addWidget(self.settings_btn)

        layout.addLayout(settings_row)
        # ---------------- Section Colours ----------------
        self.section1_widget.setStyleSheet("""
        QWidget {
            background-color: #243b55;
            border: 1px solid #345a7a;
            border-radius: 10px;
            padding: 8px;
        }
        """)

        self.section2_widget.setStyleSheet("""
        QWidget {
            background-color: #254d32;
            border: 1px solid #3a7a52;
            border-radius: 10px;
            padding: 8px;
        }
        """)

        self.section3_widget.setStyleSheet("""
        QWidget {
            background-color: #4a3320;
            border: 1px solid #7a5135;
            border-radius: 10px;
            padding: 8px;
        }
        """)

        self.section4_widget.setStyleSheet("""
        QWidget {
            background-color: #3b2a4a;
            border: 1px solid #6a4a7a;
            border-radius: 10px;
            padding: 8px;
        }
        """)
        self.setLayout(layout)
        QTimer.singleShot(0, lambda: self.home_name.setFocus())

    # ---------------- Shared helpers ----------------
    
    def toggle_section1(self):
        visible = self.section1_content.isVisible()

        self.section1_content.setVisible(not visible)

        if visible:
            self.section1_header.setText("▶ Section 1 - Home Creation")
        else:
            self.section1_header.setText("▼ Section 1 - Home Creation")

    def toggle_section2(self):
        visible = self.section2_content.isVisible()

        self.section2_content.setVisible(not visible)

        if visible:
            self.section2_header.setText("▶ Section 2 - Search")
        else:
            self.section2_header.setText("▼ Section 2 - Search")

    def toggle_section3(self):
        visible = self.section3_content.isVisible()

        self.section3_content.setVisible(not visible)

        if visible:
            self.section3_header.setText("▶ Section 3 - Quick Access")
        else:
            self.section3_header.setText("▼ Section 3 - Quick Access")

    def toggle_section4(self):
        visible = self.section4_content.isVisible()

        self.section4_content.setVisible(not visible)

        if visible:
            self.section4_header.setText("▶ Section 4 - HOME TP")
        else:
            self.section4_header.setText("▼ Section 4 - HOME TP")
        
    def apply_prefix_ui_state(self):
        choice = self.prefix_combo.currentText()

        is_custom = choice == "custom"
        self.prefix_custom.setVisible(is_custom)

        if choice == "home":
            self.home_name.setPlaceholderText("Home Name (e.g. iron)")
        elif choice == "warp":
            self.home_name.setPlaceholderText("Warp Name (e.g. xp)")
        elif choice == "command":
            self.home_name.setPlaceholderText("Command (e.g. /vote)")
        elif choice == "custom":
            self.home_name.setPlaceholderText("Custom Name")

        if choice == "command":
            if not self.home_name.text().startswith("/"):
                self.home_name.setText("/")
        else:
            if self.home_name.text() == "/":
                self.home_name.clear()

        disable_number = choice in ["warp", "command"]

        if disable_number:
            self.number.clear()
            self.number.setEnabled(False)
        else:
            self.number.setEnabled(True)
    def get_selected_prefix(self, from_small=False):
        if from_small and self.small_window:
            choice = self.small_window.prefix_combo.currentText().strip().lower()
            if choice == "custom":
                return self.small_window.prefix_custom.text().strip().lower().rstrip("_")
            return choice.lower()

        choice = self.prefix_combo.currentText().strip().lower()
        if choice == "custom":
            return self.prefix_custom.text().strip().lower().rstrip("_")
        return choice.lower()
        
    def on_prefix_mode_changed(self):
        self.apply_prefix_ui_state()
        self.sync_main_to_small_inputs()

        if self.small_window:
            self.small_window.apply_prefix_ui_state()

        self.update_number_labels()

    def is_auto_send_enabled(self):
        return self.auto_send_chk.isChecked()

    def set_auto_send(self, enabled: bool):
        with QSignalBlocker(self.auto_send_chk):
            self.auto_send_chk.setChecked(enabled)

        if self.small_window:
            with QSignalBlocker(self.small_window.auto_send_chk):
                self.small_window.auto_send_chk.setChecked(enabled)

    def on_main_auto_send_changed(self, state):
        enabled = state == Qt.CheckState.Checked.value
        self.set_auto_send(enabled)

    def next_available_number(self, prefix, name):
        prefix = prefix.strip().lower()
        name = name.strip().lower()

        if prefix in ["warp", "command"]:
            return None

        if not name:
            return 1

        base = f"{prefix}_{name}" if prefix else name
        existing_lower = {h.lower() for h in self.homes}

        n = 1
        while f"{base}_{n}".lower() in existing_lower:
            n += 1

        return n
    def update_number_labels(self):
        main_prefix = self.get_selected_prefix(False)
        n_main = self.next_available_number(
            main_prefix,
            self.home_name.text().strip()
        )

        self.number.setText("" if n_main is None else str(n_main))
        self.number.setEnabled(n_main is not None)

        if self.small_window:
            small_prefix = self.get_selected_prefix(True)
            n_small = self.next_available_number(
                small_prefix,
                self.small_window.home_name.text().strip()
            )

            self.small_window.number.setText("" if n_small is None else str(n_small))
            self.small_window.number.setEnabled(n_small is not None)

    def sync_main_to_small_inputs(self):
        if not self.small_window:
            return

        with QSignalBlocker(self.small_window.prefix_combo):
            self.small_window.prefix_combo.setCurrentText(self.prefix_combo.currentText())

        with QSignalBlocker(self.small_window.prefix_custom):
            self.small_window.prefix_custom.setText(self.prefix_custom.text())

        with QSignalBlocker(self.small_window.home_name):
            self.small_window.home_name.setText(self.home_name.text())

        with QSignalBlocker(self.small_window.number):
            self.small_window.number.setText(self.number.text())

        self.small_window.apply_prefix_ui_state()

    def sync_small_to_main_inputs(self):
        if not self.small_window:
            return

        with QSignalBlocker(self.prefix_combo):
            self.prefix_combo.setCurrentText(self.small_window.prefix_combo.currentText())

        with QSignalBlocker(self.prefix_custom):
            self.prefix_custom.setText(self.small_window.prefix_custom.text())

        with QSignalBlocker(self.home_name):
            self.home_name.setText(self.small_window.home_name.text())

        with QSignalBlocker(self.number):
            self.number.setText(self.small_window.number.text())

        self.apply_prefix_ui_state()

    def on_main_inputs_changed(self):
        self.sync_main_to_small_inputs()
        self.update_number_labels()

    def run_command(self, cmd):
        pyperclip.copy(cmd)
        if self.is_auto_send_enabled():
            send_to_minecraft(cmd)

    def build_command_for_name(self, name):
        lower = name.lower()

        if lower.startswith("command_"):
            return self.strip_prefix(name)
        elif lower.startswith("warp_"):
            return f"/warp {self.strip_prefix(name)}"
        elif lower.startswith("home_"):
            return f"/home {self.strip_prefix(name)}"
        else:
            return f"/home {name}"
            
    def strip_prefix(self, name):
        lower = name.lower()

        if lower.startswith("home_"):
            return name[len("home_"):]
        elif lower.startswith("warp_"):
            return name[len("warp_"):]
        elif lower.startswith("command_"):
            return name[len("command_"):]
        else:
            return name
            
    def parse_home_series(self, name):
        name = name.strip().lower()

        if name.startswith("warp_") or name.startswith("command_"):
            return None, None

        # Style 1: home_tree_5 -> base "home_tree_"
        parts = name.rsplit("_", 1)
        if len(parts) == 2 and parts[1].isdigit():
            return parts[0] + "_", int(parts[1])

        # Style 2: tree5 -> base "tree"
        base = name.rstrip("0123456789")
        number_part = name[len(base):]

        if number_part.isdigit():
            return base, int(number_part)

        return name, 1


    def sync_main_to_tp_small(self):
        if not self.tp_small_window:
            return

        with QSignalBlocker(self.tp_small_window.tp_base):
            self.tp_small_window.tp_base.setText(self.tp_base.text())

        with QSignalBlocker(self.tp_small_window.tp_number):
            self.tp_small_window.tp_number.setText(self.tp_number.text())

    def sync_tp_small_to_main(self):
        if not self.tp_small_window:
            return

        with QSignalBlocker(self.tp_base):
            self.tp_base.setText(self.tp_small_window.tp_base.text())

        with QSignalBlocker(self.tp_number):
            self.tp_number.setText(self.tp_small_window.tp_number.text())

    def tp_load_selected(self):
        selected = self.search_list.currentItem()
        if not selected:
            QMessageBox.warning(self, "Error", "Select a home from the list first.")
            return

        name = selected.text().strip()
        base, number = self.parse_home_series(name)

        if not base:
            QMessageBox.warning(self, "Error", "Selected item is not a valid numbered home.")
            return

        self.tp_base.setText(base)
        self.tp_number.setText(str(number))
        self.sync_main_to_tp_small()

    def get_tp_home_name(self):
        base = self.tp_base.text().strip()
        number_text = self.tp_number.text().strip()

        if not base:
            return None

        if not number_text.isdigit():
            return None

        return f"{base}{int(number_text)}".lower()
        
    def find_next_existing_tp_number(self, base, current_number):
        homes_lower = {h.lower() for h in self.homes}
        base = base.strip().lower()

        for i in range(current_number + 1, current_number + 1000):
            candidate = f"{base}_{i}"
            if candidate in homes_lower:
                return i

        return None
        
    def find_previous_existing_tp_number(self, base, current_number):
        homes_lower = {h.lower() for h in self.homes}
        base = base.strip().lower()

        for i in range(current_number - 1, 0, -1):
            candidate = f"{base}_{i}"
            if candidate in homes_lower:
                return i

        return None
    
    def tp_send_current(self):
        home_name = self.get_tp_home_name()

        if not home_name:
            QMessageBox.warning(self, "Error", "Set a valid TP home and number first.")
            return

        # ✅ case-insensitive existence check
        homes_lower = {h.lower() for h in self.homes}

        if home_name not in homes_lower:
            QMessageBox.warning(self, "Missing Home", f"{home_name} does not exist.")
            return

        clean_name = self.strip_prefix(home_name)
        self.run_command(f"/home {clean_name}")

    def tp_next(self):
        base = self.tp_base.text().strip().lower()
        number_text = self.tp_number.text().strip()

        if not base:
            QMessageBox.warning(self, "Error", "Set a valid TP home base first.")
            return

        if not number_text.isdigit():
            current_number = 1
        else:
            current_number = int(number_text)

        next_number = self.find_next_existing_tp_number(base, current_number)

        if next_number is None:
            QMessageBox.information(self, "End Reached", "No more homes ahead.")
            return

        self.tp_number.setText(str(next_number))
        self.sync_main_to_tp_small()
        self.tp_send_current()
    
    def tp_prev(self):
        base = self.tp_base.text().strip().lower()
        number_text = self.tp_number.text().strip()

        if not base:
            QMessageBox.warning(self, "Error", "Set a valid TP home base first.")
            return

        if not number_text.isdigit():
            current_number = 1
        else:
            current_number = int(number_text)

        prev_number = self.find_previous_existing_tp_number(base, current_number)

        if prev_number is None:
            QMessageBox.information(self, "Start Reached", "No earlier homes found.")
            return

        self.tp_number.setText(str(prev_number))
        self.sync_main_to_tp_small()
        self.tp_send_current()

    def tp_delete_current(self):
        home_name = self.get_tp_home_name()

        if not home_name:
            QMessageBox.warning(self, "Error", "No valid home selected.")
            return

        # ✅ build case-insensitive lookup
        homes_lower_map = {h.lower(): h for h in self.homes}

        if home_name.lower() not in homes_lower_map:
            QMessageBox.warning(self, "Error", f"{home_name} not found.")
            return

        # ✅ get real stored name (correct casing)
        real_name = homes_lower_map[home_name.lower()]

        confirm = QMessageBox.question(
            self,
            "Confirm Delete",
            f"Delete {real_name}?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if confirm != QMessageBox.StandardButton.Yes:
            return

        # ✅ send delete command to Minecraft
        clean_name = self.strip_prefix(real_name)

        if real_name.lower().startswith("home_") or (
            not real_name.lower().startswith("warp_")
            and not real_name.lower().startswith("command_")
        ):
            self.run_command(f"/delhome {clean_name}")


        # ✅ remove from homes list
        self.homes.remove(real_name)
        save_file(FILE_HOMES, self.homes)

        # ✅ remove from quick access if present
        if real_name in self.quick:
            self.quick.remove(real_name)
            save_file(FILE_QUICK, self.quick)

        # ✅ refresh UI
        self.refresh_search()
        self.refresh_grid()

        # ✅ delay before moving to next (prevents PyAutoGUI crash)
        # QTimer.singleShot(300, self.tp_next)


        # self.tp_next()

    # ---------------- Settings / Small mode ----------------
    def open_settings(self):
        if self.settings_window is None:
            self.settings_window = SettingsWindow(self)

        # ✅ Small mode
        with QSignalBlocker(self.settings_window.small_mode_chk):
            self.settings_window.small_mode_chk.setChecked(
                self.small_window is not None and self.small_window.isVisible()
            )

        # ✅ TP small mode
        with QSignalBlocker(self.settings_window.tp_small_mode_chk):
            self.settings_window.tp_small_mode_chk.setChecked(
                self.tp_small_window is not None and self.tp_small_window.isVisible()
            )

        # ✅ NEW: Section visibility syncing
        with QSignalBlocker(self.settings_window.section1_chk):
            self.settings_window.section1_chk.setChecked(self.section1_widget.isVisible())

        with QSignalBlocker(self.settings_window.section2_chk):
            self.settings_window.section2_chk.setChecked(self.section2_widget.isVisible())

        with QSignalBlocker(self.settings_window.section3_chk):
            self.settings_window.section3_chk.setChecked(self.section3_widget.isVisible())

        with QSignalBlocker(self.settings_window.section4_chk):
            self.settings_window.section4_chk.setChecked(self.section4_widget.isVisible())

        self.settings_window.show()
        self.settings_window.raise_()
        self.settings_window.activateWindow()

    def set_section_visibility(self, section, enabled):
        if section == 1:
            self.section1_widget.setVisible(enabled)
        elif section == 2:
            self.section2_widget.setVisible(enabled)
        elif section == 3:
            self.section3_widget.setVisible(enabled)
        elif section == 4:
            self.section4_widget.setVisible(enabled)

    def set_small_mode(self, enabled):
        if enabled:
            if self.small_window is None:
                self.small_window = SmallModeWindow(self)

            # sync fields into small window before showing it
            self.sync_main_to_small_inputs()
            self.set_auto_send(self.is_auto_send_enabled())
            self.update_number_labels()

            self.small_window.show()
            self.small_window.raise_()
            self.small_window.activateWindow()
            self.hide()
        else:
            if self.small_window:
                self.sync_small_to_main_inputs()
                self.small_window.hide()

            self.show()
            self.raise_()
            self.activateWindow()
            self.update_number_labels()

        if self.settings_window:
            with QSignalBlocker(self.settings_window.small_mode_chk):
                self.settings_window.small_mode_chk.setChecked(
                    self.small_window is not None and self.small_window.isVisible()
                )

            with QSignalBlocker(self.settings_window.tp_small_mode_chk):
                self.settings_window.tp_small_mode_chk.setChecked(
                    self.tp_small_window is not None and self.tp_small_window.isVisible()
                )
    def set_tp_small_mode(self, enabled):
        if enabled:
            if self.tp_small_window is None:
                self.tp_small_window = TpSmallModeWindow(self)

            self.sync_main_to_tp_small()

            self.tp_small_window.show()
            self.tp_small_window.raise_()
            self.tp_small_window.activateWindow()

            # ✅ hide main like normal small mode
            self.hide()

        else:
            if self.tp_small_window:
                self.sync_tp_small_to_main()
                self.tp_small_window.hide()

            # ✅ FIX: bring main window back
            self.show()
            self.raise_()
            self.activateWindow()

        if self.settings_window:
            with QSignalBlocker(self.settings_window.tp_small_mode_chk):
                self.settings_window.tp_small_mode_chk.setChecked(enabled)
    # ---------------- Home logic ----------------
    def create_home(self):
        self.create_home_from_fields(
            self.get_selected_prefix(False),
            self.home_name.text().strip(),
            self.number.text().strip()
        )

    def create_home_from_fields(self, prefix, name, number_text=""):
        if not name:
            QMessageBox.warning(self, "Error", "Home Name required")
            return

        prefix = prefix.strip().lower()
        name = name.strip().lower().replace(" ", "_")

        base = f"{prefix}_{name}" if prefix else name

        # warp / command = no numbering
        if prefix in ["warp", "command"] or number_text == "":
            full_name = base
        else:
            if not number_text.isdigit():
                QMessageBox.warning(self, "Error", "Number must be valid")
                return

            number = int(number_text)
            existing_lower = {h.lower() for h in self.homes}

            while f"{base}_{number}".lower() in existing_lower:
                number += 1

            full_name = f"{base}_{number}"

        full_name = full_name.lower()

        self.homes.append(full_name)
        save_file(FILE_HOMES, self.homes)

        clean_name = self.strip_prefix(full_name)
        pyperclip.copy(clean_name)


        if self.is_auto_send_enabled():
            clean_name = self.strip_prefix(full_name)

            if prefix in ["home", "custom"]: 
                send_to_minecraft(f"/sethome {clean_name}")

        self.refresh_search()
        self.refresh_grid()
        self.update_number_labels()

    # ---------------- Search ----------------
    def refresh_search(self):
        query = self.search.text().lower()
        self.search_list.clear()

        for h in self.homes:
            if query in h.lower():
                self.search_list.addItem(h)

        if self.search_list.count() > 0:
            self.search_list.setCurrentRow(0)

    def search_clicked(self, item):
        name = item.text()
        cmd = self.build_command_for_name(name)

        self.run_command(cmd)

        self.search.setText("")
        self.refresh_search()

    def delete_selected_home(self):
        selected = self.search_list.currentItem()
        if not selected:
            return

        name = selected.text().strip()

        # ✅ case-insensitive lookup (same as TP delete)
        homes_lower_map = {h.lower(): h for h in self.homes}

        if name.lower() not in homes_lower_map:
            QMessageBox.warning(self, "Error", f"{name} not found.")
            return

        real_name = homes_lower_map[name.lower()]

        will_delete_in_mc = real_name.lower().startswith("home_") or (
            not real_name.lower().startswith("warp_")
            and not real_name.lower().startswith("command_")
        )

        message = f"Delete {real_name}?\n\nThis will delete from:\n- homes.txt\n- Quick Access"

        if will_delete_in_mc:
            message = f"Delete {real_name}?\n\nThis will delete from:\n- Minecraft (/delhome)\n- homes.txt\n- Quick Access"

        confirm = QMessageBox.question(
            self,
            "Confirm Delete",
            message,
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if confirm != QMessageBox.StandardButton.Yes:
            return

        # ✅ send delete command to Minecraft
        clean_name = self.strip_prefix(real_name)

        if real_name.lower().startswith("home_") or (
            not real_name.lower().startswith("warp_")
            and not real_name.lower().startswith("command_")
        ):
            self.run_command(f"/delhome {clean_name}")

        # ✅ remove from homes list
        self.homes.remove(real_name)
        save_file(FILE_HOMES, self.homes)

        # ✅ remove from quick access if present
        if real_name in self.quick:
            self.quick.remove(real_name)
            save_file(FILE_QUICK, self.quick)

        # ✅ refresh UI
        self.refresh_search()
        self.refresh_grid()
        self.update_number_labels()

    # ---------------- Quick Access ----------------
    def save_quick(self):
        selected = self.search_list.currentItem()
        if not selected:
            return

        name = selected.text().strip()

        if name not in self.quick:
            self.quick.append(name)
            save_file(FILE_QUICK, self.quick)
            self.refresh_grid()

    def add_quick(self):
        QMessageBox.information(
            self,
            "Quick Access Help",
            "home = home (home_tree_1)\n"
            "warp = warp (warp_spawn)\n"
            "command = custom command (command_/vote)\n"
            "custom = your own prefix (farm_tree, base1, etc)\n\n"
            "Homes usually use numbers.\n"
            "Warp and command usually do not."
        )

        text, ok = QInputDialog.getText(
            self,
            "Add Quick Access",
            "Enter command (command_/vote, warp_spawn, home_tree_1):"
        )

        if not ok:
            return

        text = text.strip()

        if not text:
            return

        if text not in self.quick:
            self.quick.append(text)
            save_file(FILE_QUICK, self.quick)
            self.refresh_grid()

    def remove_quick(self):
        selected = self.search_list.currentItem()

        if not selected:
            return

        name = selected.text().strip()

        if name in self.quick:
            self.quick.remove(name)
            save_file(FILE_QUICK, self.quick)
            self.refresh_search()
            self.refresh_grid()

    def quick_right_clicked(self, name):
        confirm = QMessageBox.question(
            self,
            "Remove Quick Access",
            f"Remove {name} from Quick Access?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )

        if confirm != QMessageBox.StandardButton.Yes:
            return

        if name in self.quick:
            self.quick.remove(name)
            save_file(FILE_QUICK, self.quick)
            self.refresh_grid()
            
    def refresh_grid(self):
        while self.grid.count():
            item = self.grid.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        cols = 4
        row = 0
        col = 0

        for name in self.quick:
            btn = QPushButton(name)

            # colour logic
            if name.lower().startswith("command_"):
                btn.setStyleSheet("background-color:#5a1f1f;")
            elif name.lower().startswith("home_"):
                btn.setStyleSheet("background-color:#1f5a2a;")
            elif name.lower().startswith("warp_"):
                btn.setStyleSheet("background-color:#1f3f5a;")
            else:
                # custom prefixes = treat like homes
                btn.setStyleSheet("background-color:#1f5a2a;")

            # ✅ Left click = run command
            btn.clicked.connect(lambda _, n=name: self.quick_clicked(n))

            # ✅ Right click = delete from quick access
            btn.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
            btn.customContextMenuRequested.connect(
                lambda _, n=name: self.quick_right_clicked(n)
            )

            self.grid.addWidget(btn, row, col)

            col += 1
            if col >= cols:
                col = 0
                row += 1

    def quick_clicked(self, name):
        lower = name.lower()

        if lower.startswith("command_"):
            cmd = self.strip_prefix(name)
        elif lower.startswith("warp_"):
            cmd = f"/warp {self.strip_prefix(name)}"
        elif lower.startswith("home_"):
            cmd = f"/home {self.strip_prefix(name)}"
        else:
            # custom prefixes still behave like homes
            cmd = f"/home {name}"

        self.run_command(cmd)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = App()
    window.resize(560, 760)
    window.setWindowFlag(Qt.WindowType.WindowStaysOnTopHint)
    window.show()
    sys.exit(app.exec())