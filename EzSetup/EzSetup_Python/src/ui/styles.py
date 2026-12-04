"""Hoja de estilos QSS monocromática (negro, gris y blanco) para EzSetup."""

from __future__ import annotations

from pathlib import Path
import sys


def _resolve_check_icon_rule() -> str:
    """Resuelve la ruta de assets/check_dark.png para QCheckBox::indicator:checked."""
    candidates: list[Path] = []
    if getattr(sys, "frozen", False):
        candidates.append(Path(sys.executable).resolve().parent / "assets" / "check_dark.png")
        meipass = getattr(sys, "_MEIPASS", None)
        if meipass:
            candidates.append(Path(meipass).resolve() / "assets" / "check_dark.png")
    candidates.append(Path(__file__).resolve().parents[2] / "assets" / "check_dark.png")

    for icon_path in candidates:
        if icon_path.is_file():
            return f'    image: url("{icon_path.as_posix()}");'
    return ""


_CHECK_ICON_RULE = _resolve_check_icon_rule()

DARK_THEME_QSS = """
QMainWindow, QWidget {
    background-color: #191D2B;
    color: #EDF2F7;
    font-family: "Segoe UI", "Inter", sans-serif;
    font-size: 13px;
}

QFrame#TopBar {
    background-color: #131622;
    border-bottom: 1px solid #343D59;
}

QLabel#AppTitle {
    font-family: "Segoe UI", "Inter", sans-serif;
    font-size: 15pt;
    font-weight: 700;
    color: #EDF2F7;
    background-color: transparent;
}

QLabel#AppTitle[profile="eidico"] {
    color: #EDF2F7;
}

/* Badges semánticos de estado */
QLabel#AdminBadgeOk {
    background-color: #064e3b;
    color: #6ee7b7;
    border: 1px solid #10b981;
    border-radius: 9px;
    padding: 3px 10px;
    font-size: 11px;
    font-weight: 600;
}

QLabel#AdminBadgeWarn {
    background-color: #451a03;
    color: #fcd34d;
    border: 1px solid #f59e0b;
    border-radius: 9px;
    padding: 3px 10px;
    font-size: 11px;
    font-weight: 600;
}

QPushButton#AdminBadgeWarnBtn {
    background-color: #451a03;
    color: #fcd34d;
    border: 1px solid #f59e0b;
    border-radius: 9px;
    padding: 2px 9px;
    font-size: 11px;
    font-weight: 600;
}

QPushButton#AdminBadgeWarnBtn:hover {
    background-color: #78350f;
    color: #fef3c7;
}

QLabel[statusRole="serverBadge"], QLabel[statusRole="netBadge"] {
    background-color: #22283B;
    color: #B0BCD6;
    border: 1px solid #343D59;
    border-radius: 9px;
    padding: 3px 10px;
    font-size: 11px;
    font-weight: 600;
}

QLabel[statusState="online"] {
    background-color: #064e3b;
    color: #6ee7b7;
    border: 1px solid #10b981;
}

QLabel[statusState="offline"] {
    background-color: #450a0a;
    color: #fca5a5;
    border: 1px solid #ef4444;
}

QLabel[statusState="checking"] {
    background-color: #22283B;
    color: #B0BCD6;
    border: 1px solid #343D59;
}

/* Navegación lateral */
QFrame#SidebarPanel {
    background-color: #131622;
    border: none;
    border-right: 1px solid #343D59;
}

QPushButton#NavButton {
    background-color: transparent;
    color: #B0BCD6;
    border: none;
    border-left: 3px solid transparent;
    border-radius: 5px;
    padding: 9px 12px;
    text-align: left;
    font-size: 13px;
    font-weight: 500;
}

QPushButton#NavButton:hover {
    background-color: #22283B;
    color: #EDF2F7;
}

QPushButton#NavButton:checked {
    background-color: #232B45;
    border-left: 3px solid #E05263;
    color: #EDF2F7;
    font-weight: 600;
}

QPushButton#NavButton[submenuActive="true"] {
    background-color: #1D2233;
    border-left: 3px solid transparent;
    color: #EDF2F7;
    font-weight: 600;
}

QPushButton#SubNavButton {
    background-color: transparent;
    color: #B0BCD6;
    border: none;
    border-left: 3px solid transparent;
    border-radius: 5px;
    padding: 6px 10px 6px 10px;
    text-align: left;
    font-size: 12px;
    font-weight: 500;
}

QPushButton#SubNavButton:hover {
    background-color: #22283B;
    color: #EDF2F7;
}

QPushButton#SubNavButton:checked {
    background-color: #232B45;
    border-left: 3px solid #E05263;
    color: #EDF2F7;
    font-weight: 600;
}

QFrame#SidebarDivider {
    background-color: #232B45;
    border: none;
    max-height: 1px;
    margin: 4px 4px;
}

QLabel#SidebarSectionTitle {
    color: #93C5FD;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 0.6px;
    padding: 2px 8px 2px 8px;
}

QPushButton#QuickAccessButton {
    background-color: #1D2233;
    color: #EDF2F7;
    border: 1px solid #343D59;
    border-radius: 6px;
    padding: 6px 10px;
    text-align: left;
    font-size: 12px;
    font-weight: 500;
}

QPushButton#QuickAccessButton:hover {
    background-color: #283047;
    border-color: #E05263;
    color: #EDF2F7;
}

QPushButton#QuickAccessButton:pressed {
    background-color: #232B45;
    border-color: #C83E4F;
}

QFrame#NetworkStatusBar {
    background-color: transparent;
    border: none;
    border-bottom: 1px solid #232B45;
}

QFrame#ContentToolbar {
    background-color: #191D2B;
    border: none;
    border-bottom: 1px solid #232B45;
}

QLineEdit#SearchInput {
    background-color: #131622;
    color: #EDF2F7;
    border: 1px solid #343D59;
    border-radius: 6px;
    padding: 4px 10px;
    font-size: 12px;
}

QLineEdit#SearchInput:focus {
    border-color: #B0BCD6;
}

QScrollArea {
    border: none;
    background-color: #191D2B;
}

QLabel#PageHeader {
    font-size: 17px;
    font-weight: 700;
    color: #EDF2F7;
    background-color: transparent;
}

QLabel#SubgroupTitle {
    font-size: 11px;
    font-weight: 700;
    color: #93C5FD;
    text-transform: uppercase;
    letter-spacing: 0.6px;
    margin-top: 6px;
    margin-bottom: 2px;
    background-color: transparent;
}

/* Filas horizontales */
QFrame#ActionRow {
    background-color: #22283B;
    border: 1px solid #343D59;
    border-radius: 7px;
}

QFrame#ActionRow:hover {
    background-color: #2B334B;
    border-color: #4A5578;
}

QFrame#CredentialCard {
    background-color: #22283B;
    border: 1px solid #343D59;
    border-radius: 8px;
}

QLabel#RowTitle {
    font-size: 13px;
    font-weight: 600;
    color: #EDF2F7;
    background-color: transparent;
}

QLabel#RowMeta {
    font-family: "Consolas", "Cascadia Mono", monospace;
    font-size: 12px;
    color: #A8A8B3;
    background-color: transparent;
}

QLabel#RowSubtitle {
    font-size: 12px;
    color: #A8A8B3;
    background-color: transparent;
}

QLabel#RowBadgeOk {
    background-color: #064e3b;
    color: #6ee7b7;
    border: 1px solid #10b981;
    border-radius: 8px;
    padding: 3px 10px;
    font-size: 10px;
    font-weight: 600;
}

QLabel#RowBadgeWarn {
    background-color: #451a03;
    color: #fcd34d;
    border: 1px solid #f59e0b;
    border-radius: 8px;
    padding: 3px 10px;
    font-size: 10px;
    font-weight: 600;
}

QLabel#RowBadgeMuted {
    background-color: #22283B;
    color: #B0BCD6;
    border: 1px solid #343D59;
    border-radius: 8px;
    padding: 3px 10px;
    font-size: 10px;
    font-weight: 600;
}

/* Botones monocromáticos */
QPushButton {
    background-color: #22283B;
    color: #E4E4E7;
    border: 1px solid #343D59;
    border-radius: 5px;
    padding: 5px 11px;
    font-size: 12px;
    font-weight: 600;
}

QPushButton[compact="true"] {
    padding: 4px 8px;
}

QPushButton:hover {
    background-color: #2A2E37;
    border-color: #3E434F;
}

QPushButton:pressed {
    background-color: #131622;
}

QPushButton:disabled {
    background-color: #131622;
    color: #52525B;
    border-color: #343D59;
}

QPushButton#MoreButton {
    background-color: #22283B;
    border: 1px solid #343D59;
    border-radius: 5px;
    padding: 0px;
    min-width: 20px;
    max-width: 20px;
    min-height: 20px;
    max-height: 20px;
}

QPushButton#MoreButton:hover {
    background-color: #272B33;
    border: 1px solid #3F4451;
}

QPushButton#MoreButton:pressed {
    background-color: #131622;
    border: 1px solid #3F4451;
}

QPushButton#MoreButton::menu-indicator {
    image: none;
    width: 0px;
}

QPushButton#EyeButton {
    padding: 0px;
    min-width: 32px;
    max-width: 32px;
    min-height: 30px;
    max-height: 30px;
}

QPushButton#PrimaryButton, QPushButton[role="primary"] {
    background-color: #2563EB;
    border: 1px solid #3B82F6;
    color: #F8FAFC;
}

QPushButton#PrimaryButton:hover, QPushButton[role="primary"]:hover {
    background-color: #1D4ED8;
    border: 1px solid #60A5FA;
    color: #FFFFFF;
}

QPushButton#PrimaryButton:pressed, QPushButton[role="primary"]:pressed {
    background-color: #1E40AF;
    border: 1px solid #3B82F6;
    color: #FFFFFF;
}

QPushButton#PrimaryButton:disabled, QPushButton[role="primary"]:disabled {
    background-color: #1E293B;
    border: 1px solid #334155;
    color: #64748B;
}

QPushButton#QueryButton, QPushButton[role="query"] {
    background-color: #1A334A;
    border: 1px solid #38BDF8;
    color: #E0F2FE;
}

QPushButton#QueryButton:hover, QPushButton[role="query"]:hover {
    background-color: #23485B;
    border-color: #93C5FD;
}

QPushButton#QueryButton:pressed, QPushButton[role="query"]:pressed {
    background-color: #162C38;
}

QPushButton#ReportButton, QPushButton[role="report"] {
    background-color: #282552;
    border: 1px solid #7C6CF0;
    color: #EDE9FE;
}

QPushButton#ReportButton:hover, QPushButton[role="report"]:hover {
    background-color: #35306B;
    border-color: #A78BFA;
}

QPushButton#ReportButton:pressed, QPushButton[role="report"]:pressed {
    background-color: #221F44;
}

QWidget#ActionColumn {
    min-width: 168px;
    background-color: transparent;
}

QPushButton#SuccessButton {
    background-color: #064E3B;
    border: 1px solid #10B981;
    color: #D1FAE5;
}

QPushButton#SuccessButton:hover {
    background-color: #065F46;
    border-color: #34D399;
}

QPushButton#SuccessButton:pressed {
    background-color: #064E3B;
}

QPushButton#DangerButton {
    background-color: #E05263;
    border: 1px solid #E05263;
    color: #FFFFFF;
}

QPushButton#DangerButton:hover {
    background-color: #C83E4F;
    border-color: #C83E4F;
}

QMenu {
    background-color: #131622;
    color: #EDF2F7;
    border: 1px solid #343D59;
    border-radius: 8px;
    padding: 6px;
}

QMenu::item {
    padding: 7px 14px;
    border-radius: 6px;
    font-size: 12px;
}

QMenu::item:selected {
    background-color: #232B45;
    color: #EDF2F7;
}

/* Panel inferior de log */
QFrame#LogPanel {
    background-color: #131622;
    border-top: 1px solid #343D59;
}

QLabel#LogHeaderLabel {
    font-size: 11px;
    font-weight: 700;
    color: #B0BCD6;
    background-color: transparent;
}

QLabel#LastLogEvent {
    font-family: "Consolas", "Cascadia Mono", monospace;
    font-size: 11px;
    color: #D4D4D8;
    background-color: transparent;
}

QPlainTextEdit#LogOutput, QPlainTextEdit#DiagnosticOutput {
    background-color: #161A26;
    color: #EDF2F7;
    border: 1px solid #343D59;
    border-radius: 5px;
    font-family: "Consolas", "Cascadia Mono", monospace;
    font-size: 12px;
    padding: 5px;
}

/* Diálogos y controles */
QDialog, QMessageBox {
    background-color: #191D2B;
}

QDialog QLabel, QMessageBox QLabel {
    background-color: transparent;
    color: #EDF2F7;
}

QLineEdit, QComboBox, QDateEdit, QSpinBox, QPlainTextEdit {
    background-color: #161A26;
    color: #EDF2F7;
    border: 1px solid #343D59;
    border-radius: 5px;
    padding: 5px 9px;
}

QWidget#TransparentRow {
    background-color: transparent;
    border: none;
}

QDateEdit {
    min-height: 32px;
    padding: 4px 26px 4px 9px;
}

QDateEdit::drop-down {
    subcontrol-origin: border;
    subcontrol-position: top right;
    width: 24px;
    border-left: 1px solid #343D59;
    border-top-right-radius: 5px;
    border-bottom-right-radius: 5px;
    background-color: #22283B;
}

QDateEdit::drop-down:hover {
    background-color: #2B334B;
}

QDateEdit::drop-down:disabled {
    background-color: #141824;
    border-left: 1px solid #2A3147;
}

QDateEdit::down-arrow {
    width: 0px;
    height: 0px;
    border-left: 4px solid transparent;
    border-right: 4px solid transparent;
    border-top: 5px solid #EDF2F7;
}

QDateEdit::down-arrow:disabled {
    border-top-color: #64748B;
}

QLineEdit:focus, QComboBox:focus, QDateEdit:focus, QSpinBox:focus, QPlainTextEdit:focus {
    border-color: #3B82F6;
}

QLineEdit:disabled, QComboBox:disabled, QDateEdit:disabled, QSpinBox:disabled {
    background-color: #141824;
    color: #52525B;
    border-color: #2A3147;
}

QComboBox:disabled {
    background-color: #141824;
    color: #8E8E98;
    border-color: #343D59;
}

QTabWidget::pane {
    border: none;
    border-top: 1px solid #343D59;
    background-color: #191D2B;
}

QTabBar::tab {
    background-color: #131622;
    color: #B0BCD6;
    border: 1px solid #343D59;
    border-bottom: none;
    border-top-left-radius: 5px;
    border-top-right-radius: 5px;
    padding: 7px 14px;
    margin-right: 4px;
    font-size: 12px;
    font-weight: 600;
}

QTabBar::tab:hover {
    background-color: #22283B;
    color: #EDF2F7;
}

QTabBar::tab:selected {
    background-color: #232B45;
    color: #EDF2F7;
    border-color: #4A5578;
}

QComboBox QAbstractItemView {
    background-color: #131622;
    color: #EDF2F7;
    border: 1px solid #343D59;
    selection-background-color: #343D59;
    selection-color: #EDF2F7;
}

QCalendarWidget {
    min-width: 300px;
    min-height: 220px;
    background-color: #131622;
    color: #EDF2F7;
    border: 1px solid #343D59;
}

QCalendarWidget QWidget {
    background-color: #131622;
    color: #EDF2F7;
}

QCalendarWidget QWidget#qt_calendar_navigationbar {
    background-color: #232B45;
    min-height: 30px;
    border-bottom: 1px solid #343D59;
}

QCalendarWidget QToolButton {
    color: #EDF2F7;
    background-color: transparent;
    font-weight: 600;
    border: none;
    padding: 3px 6px;
}

QCalendarWidget QToolButton:hover {
    background-color: #343D59;
    border-radius: 4px;
}

QCalendarWidget QAbstractItemView {
    background-color: #131622;
    color: #EDF2F7;
    selection-background-color: #EDF2F7;
    selection-color: #111111;
    outline: 0;
}

QCalendarWidget QSpinBox {
    background-color: #131622;
    color: #EDF2F7;
    border: 1px solid #343D59;
    border-radius: 4px;
}

QCheckBox, QRadioButton {
    spacing: 7px;
    color: #E4E4E7;
    background-color: transparent;
}

QCheckBox:disabled {
    color: #B0BCD6;
}

QCheckBox::indicator {
    width: 16px;
    height: 16px;
    border: 1px solid #52525B;
    background-color: #131622;
    border-radius: 4px;
}

QCheckBox::indicator:hover {
    border-color: #B0BCD6;
    background-color: #22283B;
}

QCheckBox::indicator:checked {
    border: 1px solid #EDF2F7;
    background-color: #EDF2F7;
__CHECK_ICON_RULE__
}

QCheckBox::indicator:checked:hover {
    border-color: #DCDCE0;
    background-color: #DCDCE0;
}

QCheckBox::indicator:disabled {
    border-color: #343D59;
    background-color: #141824;
}

QCheckBox::indicator:checked:disabled {
    border-color: #B0BCD6;
    background-color: #B0BCD6;
__CHECK_ICON_RULE__
}

QRadioButton::indicator {
    width: 14px;
    height: 14px;
    border-radius: 9px;
    border: 2px solid #B0BCD6;
    background-color: #131622;
}

QRadioButton::indicator:hover {
    border-color: #D4D4D8;
}

QRadioButton::indicator:checked {
    border: 2px solid #EDF2F7;
    background-color: qradialgradient(
        cx: 0.5, cy: 0.5, radius: 0.5,
        fx: 0.5, fy: 0.5,
        stop: 0.0 #EDF2F7,
        stop: 0.42 #EDF2F7,
        stop: 0.48 #131622,
        stop: 1.0 #131622
    );
}

QRadioButton::indicator:disabled {
    border-color: #4A5578;
    background-color: #141824;
}

QProgressBar {
    background-color: #131622;
    border: 1px solid #343D59;
    border-radius: 5px;
    text-align: center;
    color: #EDF2F7;
    height: 18px;
}

QProgressBar::chunk {
    background-color: #525866;
    border-radius: 4px;
}

QScrollBar:vertical {
    background: transparent;
    width: 11px;
    margin: 2px 1px 2px 1px;
    border: none;
}

QScrollBar:horizontal {
    background: transparent;
    height: 11px;
    margin: 1px 2px 1px 2px;
    border: none;
}

QScrollBar::handle:vertical, QScrollBar::handle:horizontal {
    background: #343D59;
    border-radius: 5px;
    min-height: 30px;
    min-width: 30px;
}

QScrollBar::handle:vertical:hover, QScrollBar::handle:horizontal:hover {
    background: #4A5578;
}

QScrollBar::handle:vertical:pressed, QScrollBar::handle:horizontal:pressed {
    background: #E05263;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical,
QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal,
QScrollBar::up-arrow, QScrollBar::down-arrow,
QScrollBar::left-arrow, QScrollBar::right-arrow {
    height: 0px;
    width: 0px;
    background: none;
    border: none;
}

QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical,
QScrollBar::add-page:horizontal, QScrollBar::sub-page:horizontal {
    background: transparent;
}
""".replace("__CHECK_ICON_RULE__", _CHECK_ICON_RULE)
