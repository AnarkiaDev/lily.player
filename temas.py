"""
Temas visuais da Lily.

Cada tema é uma string de folha de estilo (QSS) aplicada na janela
principal. Para adicionar um tema novo, basta criar outra constante e
registrá-la no dicionário TEMAS.
"""

# ---------------------------------------------------------------------------
# Bocchi: modo noturno fofo, adesivos e botões arredondados.
# ---------------------------------------------------------------------------
TEMA_BOCCHI = """
QMainWindow, QWidget {
    background-color: #2B1B24;
    color: #F5EDF0;
    font-family: "DejaVu Sans", "Segoe UI", "Arial", sans-serif;
    font-size: 13px;
}

QWidget#areaPlayer {
    background-color: #2B1B24;
}

QFrame#cabecalho {
    background-color: #2B1B24;
    border: none;
    border-bottom: 2px dotted #D89AAF;
    border-radius: 0px;
}

QLabel#logo {
    color: #F5EDF0;
    font-size: 22px;
    font-weight: bold;
}

QLabel#relogio {
    color: #F5EDF0;
    background-color: #3A2430;
    border: 2px dotted #D89AAF;
    border-radius: 12px;
    padding: 4px 12px;
    font-family: "DejaVu Sans", "Segoe UI", "Arial", sans-serif;
    font-size: 13px;
    font-weight: bold;
}

QLabel#capa {
    background-color: #3A2430;
    border: 3px dotted #D89AAF;
    border-radius: 0px;
    color: #F5EDF0;
    font-size: 24px;
    font-weight: bold;
}

QLabel#tituloMusica {
    background: transparent;
    border: none;
    color: #F5EDF0;
    font-size: 24px;
    font-weight: bold;
}

QLabel#artistaMusica {
    background: transparent;
    border: none;
    color: #F5EDF0;
    font-size: 14px;
}

QLabel#tempo {
    background: transparent;
    border: none;
    color: #F5EDF0;
    min-width: 40px;
}

QLabel#tituloPainel {
    background: transparent;
    border: none;
    color: #F5EDF0;
    font-size: 15px;
    font-weight: bold;
}

QLabel#musicaTocando {
    background-color: #8E4F68;
    color: #FFF5F5;
    border: 2px dotted #D89AAF;
    border-radius: 8px;
    padding: 2px 6px;
    font-weight: bold;
}

QPushButton {
    background-color: #FFB6C1;
    color: #F5EDF0;
    border: 2px solid #C98AA3;
    border-radius: 18px;
    padding: 8px 18px;
    font-weight: bold;
}

QPushButton#botaoControle {
    border-radius: 22px;
    padding: 12px 26px;
    font-size: 15px;
}

QPushButton#botaoAuxiliar {
    border-radius: 16px;
    padding: 7px 16px;
    font-size: 12px;
}

QPushButton#botaoMinimizar {
    border-radius: 12px;
    padding: 6px 12px;
    font-size: 12px;
}

QPushButton:hover,
QPushButton#botaoControle:hover,
QPushButton#botaoAuxiliar:hover,
QPushButton#botaoMinimizar:hover {
    background-color: #FF9EB5;
    color: #FFF5F5;
}

QPushButton:pressed,
QPushButton#botaoControle:pressed,
QPushButton#botaoAuxiliar:pressed,
QPushButton#botaoMinimizar:pressed {
    background-color: #FF8FAB;
    color: #FFF5F5;
}

QPushButton:disabled {
    color: #C9A7B4;
    border-color: #C9A7B4;
}

QTabWidget::pane {
    background: transparent;
    border: none;
}

QTabBar::tab {
    background-color: #3A2430;
    color: #F5EDF0;
    border: 2px dotted #D89AAF;
    border-bottom: none;
    border-top-left-radius: 10px;
    border-top-right-radius: 10px;
    padding: 7px 18px;
}

QTabBar::tab:selected {
    background-color: #8E4F68;
    color: #FFF5F5;
}

QTabBar::tab:hover {
    background-color: #4A2E3B;
    color: #F5EDF0;
}

QListWidget {
    background-color: #3E2723;
    color: #F5EDF0;
    border: 3px dotted #D89AAF;
    border-radius: 14px;
    outline: none;
    padding: 4px;
}

QListWidget::item {
    padding: 7px;
    border: none;
}

QListWidget::item:hover {
    background-color: #4A2E3B;
}

QListWidget::item:selected,
QListWidget::item:selected:!active {
    background-color: #8E4F68;
    color: #FFF5F5;
}

QSlider::groove:horizontal {
    height: 8px;
    background-color: #3A2430;
    border: 2px dotted #D89AAF;
    border-radius: 4px;
}

QSlider::sub-page:horizontal {
    background-color: #FFB6C1;
    border-radius: 4px;
}

QSlider::handle:horizontal {
    background-color: #FFB6C1;
    border: 2px solid #2B1B24;
    width: 18px;
    margin: -7px 0;
    border-radius: 9px;
}

QComboBox {
    background-color: #3A2430;
    color: #F5EDF0;
    border: 2px dotted #D89AAF;
    border-radius: 10px;
    padding: 4px 8px;
}

QComboBox QAbstractItemView {
    background-color: #3E2723;
    color: #F5EDF0;
    border: 2px dotted #D89AAF;
    selection-background-color: #8E4F68;
    selection-color: #FFF5F5;
    outline: none;
}

QStatusBar {
    background-color: #24161E;
    color: #F5EDF0;
    border-top: 2px dotted #D89AAF;
}

QStatusBar::item {
    border: none;
}

QScrollBar:vertical {
    background-color: #24161E;
    width: 10px;
    margin: 0px;
}

QScrollBar::handle:vertical {
    background-color: #FFB6C1;
    min-height: 20px;
    border-radius: 5px;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}

QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
    background: none;
}

QToolTip {
    background-color: #3A2430;
    color: #F5EDF0;
    border: 2px dotted #D89AAF;
    padding: 4px;
}
"""


# ---------------------------------------------------------------------------
# Oyasumi Punpun: melancólico, serifado e com muito espaço vazio.
# ---------------------------------------------------------------------------
TEMA_PUNPUN = """
QMainWindow, QWidget {
    background-color: #000000;
    color: #EEEEAA;
    font-family: "Courier New", "Consolas", monospace;
    font-size: 13px;
}

QWidget#areaPlayer {
    background-color: #000000;
}

QLabel, QPushButton, QTabBar::tab, QListWidget, QListWidget::item,
QComboBox, QComboBox QAbstractItemView, QStatusBar, QToolTip {
    text-transform: uppercase;
}

QFrame#cabecalho {
    background-color: #000000;
    border: none;
    border-bottom: 1px solid #FFFFFF;
    border-radius: 0px;
}

QLabel#logo {
    color: #FFFFFF;
    font-family: "Courier New", "Consolas", monospace;
    font-size: 21px;
    font-weight: bold;
}

QLabel#relogio {
    color: #EEEEAA;
    background-color: #000000;
    border: 1px solid #FFFFFF;
    border-radius: 0px;
    padding: 4px 10px;
    font-family: "Courier New", "Consolas", monospace;
    font-size: 13px;
}

QLabel#capa {
    background-color: #111111;
    border: 1px solid #FFFFFF;
    border-radius: 0px;
    color: #EEEEAA;
    font-size: 22px;
}

QLabel#tituloMusica {
    background: transparent;
    border: none;
    color: #EEEEAA;
    font-size: 24px;
    font-weight: bold;
}

QLabel#artistaMusica {
    background: transparent;
    border: none;
    color: #EEEEAA;
    font-size: 14px;
}

QLabel#tempo {
    background: transparent;
    border: none;
    color: #EEEEAA;
    min-width: 40px;
}

QLabel#tituloPainel {
    background: transparent;
    border: none;
    color: #EEEEAA;
    font-size: 15px;
    font-weight: bold;
}

QLabel#musicaTocando {
    background-color: #FFFFFF;
    color: #000000;
    border: none;
    border-radius: 0px;
    padding: 2px 6px;
    font-weight: bold;
}

QPushButton {
    background-color: transparent;
    color: #FFFFFF;
    border: 1px solid #FFFFFF;
    border-radius: 0px;
    padding: 6px 12px;
    font-family: "Courier New", "Consolas", monospace;
}

QPushButton#botaoControle {
    padding: 4px 8px;
    font-size: 12px;
}

QPushButton#botaoAuxiliar {
    padding: 5px 10px;
}

QPushButton#botaoMinimizar {
    padding: 4px 10px;
}

QPushButton:hover,
QPushButton#botaoControle:hover,
QPushButton#botaoAuxiliar:hover,
QPushButton#botaoMinimizar:hover {
    background-color: #111111;
    color: #FFFFFF;
}

QPushButton:pressed,
QPushButton#botaoControle:pressed,
QPushButton#botaoAuxiliar:pressed,
QPushButton#botaoMinimizar:pressed {
    background-color: #FFFFFF;
    color: #000000;
}

QPushButton:disabled {
    color: #666666;
    border-color: #666666;
}

QTabWidget::pane {
    background: transparent;
    border: none;
}

QTabBar::tab {
    background-color: #000000;
    color: #A0B0A0;
    border: none;
    border-bottom: 1px solid #FFFFFF;
    padding: 8px 18px;
    font-family: "Courier New", "Consolas", monospace;
}

QTabBar::tab:selected {
    color: #EEEEAA;
    border-bottom: 1px solid #FFFFFF;
}

QTabBar::tab:hover {
    color: #FFFFFF;
}

QListWidget {
    background-color: #111111;
    color: #A0B0A0;
    border: 1px solid #FFFFFF;
    border-radius: 0px;
    outline: none;
    font-family: "Courier New", "Consolas", monospace;
}

QListWidget::item {
    padding: 7px;
    border: none;
}

QListWidget::item:hover {
    background-color: #1A1A1A;
    color: #C0C0C0;
}

QListWidget::item:selected,
QListWidget::item:selected:!active {
    background-color: #FFFFFF;
    color: #000000;
}

QSlider::groove:horizontal {
    height: 6px;
    background-color: #333333;
    border: 1px solid #FFFFFF;
    border-radius: 0px;
}

QSlider::sub-page:horizontal {
    background-color: #FFFFFF;
    border-radius: 0px;
}

QSlider::handle:horizontal {
    background-color: #FFFFFF;
    border: 1px solid #FFFFFF;
    width: 10px;
    margin: -3px 0;
    border-radius: 0px;
}

QComboBox {
    background-color: #000000;
    color: #FFFFFF;
    border: 1px solid #FFFFFF;
    border-radius: 0px;
    padding: 4px 8px;
    font-family: "Courier New", "Consolas", monospace;
}

QComboBox QAbstractItemView {
    background-color: #111111;
    color: #A0B0A0;
    border: 1px solid #FFFFFF;
    selection-background-color: #FFFFFF;
    selection-color: #000000;
    outline: none;
    font-family: "Courier New", "Consolas", monospace;
}

QStatusBar {
    background-color: #000000;
    color: #EEEEAA;
    border-top: 1px solid #FFFFFF;
}

QStatusBar::item {
    border: none;
}

QScrollBar:vertical {
    background-color: #000000;
    width: 10px;
    margin: 0px;
    border: 1px solid #FFFFFF;
}

QScrollBar::handle:vertical {
    background-color: #FFFFFF;
    min-height: 20px;
    border-radius: 0px;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}

QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
    background: none;
}

QToolTip {
    background-color: #111111;
    color: #EEEEAA;
    border: 1px solid #FFFFFF;
    padding: 4px;
    font-family: "Courier New", "Consolas", monospace;
}
"""


# ---------------------------------------------------------------------------
# Hotline Miami: neon ácido, monoespaçado e bordas grossas.
# ---------------------------------------------------------------------------
TEMA_HOTLINE = """
QMainWindow, QWidget {
    background-color: #1A0B2E;
    color: #FF00FF;
    font-family: "DejaVu Sans Mono", "Consolas", monospace;
    font-size: 13px;
}

QWidget#areaPlayer {
    background-color: #1A0B2E;
}

QFrame#cabecalho {
    background-color: #1A0B2E;
    border: none;
    border-bottom: 2px solid #00FFFF;
    border-radius: 0px;
}

QFrame#barraControles {
    background-color: #240F3D;
    border: 2px solid #FF00FF;
}

QFrame#topoHotline {
    background-color: #240F3D;
    border: 4px solid #00FFFF;
    border-radius: 0px;
}

QFrame#barraHotlineArcade {
    background-color: #12061F;
    border: 4px solid #00FFFF;
    border-radius: 0px;
}

QFrame#barraHotlineArcade QPushButton#botaoControle {
    background-color: #240F3D;
    color: #00FFFF;
    border: 4px solid #FF00FF;
    border-radius: 0px;
    padding: 8px 18px;
    font-size: 20px;
    font-weight: bold;
}

QFrame#barraHotlineArcade QPushButton#botaoControle:hover {
    background-color: #FF00FF;
    color: #1A0B2E;
    border-color: #00FFFF;
}

QFrame#barraHotlineArcade QPushButton#botaoControle:pressed {
    background-color: #00FFFF;
    color: #1A0B2E;
    border-color: #FF00FF;
}

QWidget#paginaHotline QPushButton#botaoAuxiliar {
    border: 4px solid #00FFFF;
    padding: 6px 10px;
    font-weight: bold;
}

QLabel#tituloHotline {
    background: transparent;
    border: none;
    color: #FF00FF;
    font-size: 36px;
    font-weight: bold;
    letter-spacing: 2px;
}

QLabel#artistaHotline {
    background: transparent;
    border: none;
    color: #00FFFF;
    font-size: 15px;
}

QLabel#tituloHotlinePainel {
    background: transparent;
    border: none;
    color: #00FFFF;
    font-weight: bold;
}

QComboBox#comboPlaylistHotline {
    background-color: #12061F;
    color: #00FFFF;
    border: 4px solid #FF00FF;
    border-radius: 0px;
    padding: 4px 8px;
    font-weight: bold;
}

QComboBox#comboPlaylistHotline QAbstractItemView {
    background-color: #12061F;
    color: #00FFFF;
    border: 4px solid #FF00FF;
    selection-background-color: #00FFFF;
    selection-color: #1A0B2E;
    outline: none;
}

QWidget#paginaHotline QTabBar::tab {
    background-color: #12061F;
    color: #00FFFF;
    border: 4px solid #FF00FF;
    border-bottom: none;
    padding: 8px 20px;
    font-size: 15px;
    font-weight: bold;
}

QWidget#paginaHotline QTabBar::tab:selected {
    background-color: #00FFFF;
    color: #1A0B2E;
}

QWidget#paginaHotline QTabBar::tab:hover {
    background-color: #FF00FF;
    color: #1A0B2E;
}

QWidget#paginaHotline QListWidget {
    background-color: #12061F;
    color: #FF00FF;
    border: 4px solid #00FFFF;
    font-size: 16px;
    font-weight: bold;
}

QWidget#paginaHotline QListWidget::item {
    padding: 11px 9px;
}

QWidget#paginaHotline QListWidget::item:selected,
QWidget#paginaHotline QListWidget::item:selected:!active {
    background-color: #FF00FF;
    color: #1A0B2E;
}

QLabel#logo {
    color: #00FFFF;
    font-size: 22px;
    font-weight: bold;
    letter-spacing: 2px;
}

QLabel#relogio {
    color: #00FFFF;
    background-color: #12061F;
    border: 2px solid #FF00FF;
    border-radius: 0px;
    padding: 4px 10px;
    font-family: "DejaVu Sans Mono", "Consolas", monospace;
    font-size: 13px;
    font-weight: bold;
}

QLabel#capa {
    background-color: #12061F;
    border: 2px solid #00FFFF;
    border-radius: 0px;
    color: #FF00FF;
    font-size: 20px;
    font-weight: bold;
}

QLabel#tituloMusica {
    background: transparent;
    border: none;
    color: #FF00FF;
    font-size: 22px;
    font-weight: bold;
}

QLabel#artistaMusica {
    background: transparent;
    border: none;
    color: #00FFFF;
    font-size: 13px;
}

QLabel#tempo {
    background: transparent;
    border: none;
    color: #00FFFF;
    min-width: 40px;
}

QLabel#tituloPainel {
    background: transparent;
    border: none;
    color: #00FFFF;
    font-weight: bold;
}

QLabel#musicaTocando {
    background-color: #FF00FF;
    color: #1A0B2E;
    border: none;
    border-radius: 0px;
    padding: 2px 6px;
    font-weight: bold;
}

QPushButton {
    background-color: #240F3D;
    color: #00FFFF;
    border: 2px solid #FF00FF;
    border-radius: 0px;
    padding: 8px 16px;
    font-family: "DejaVu Sans Mono", "Consolas", monospace;
    font-weight: bold;
}

QPushButton#botaoControle {
    padding: 12px 24px;
    font-size: 15px;
}

QPushButton#botaoAuxiliar {
    padding: 7px 14px;
}

QPushButton#botaoMinimizar {
    padding: 5px 10px;
}

QPushButton:hover,
QPushButton#botaoControle:hover,
QPushButton#botaoAuxiliar:hover,
QPushButton#botaoMinimizar:hover {
    background-color: #FF00FF;
    color: #1A0B2E;
}

QPushButton:pressed,
QPushButton#botaoControle:pressed,
QPushButton#botaoAuxiliar:pressed,
QPushButton#botaoMinimizar:pressed {
    background-color: #00FFFF;
    color: #1A0B2E;
}

QPushButton:disabled {
    color: #7A3D8F;
    border-color: #7A3D8F;
}

QTabWidget::pane {
    background: transparent;
    border: none;
}

QTabBar::tab {
    background-color: #12061F;
    color: #00FFFF;
    border: 2px solid #FF00FF;
    border-bottom: none;
    padding: 8px 18px;
}

QTabBar::tab:selected {
    background-color: #FF00FF;
    color: #1A0B2E;
}

QTabBar::tab:hover {
    background-color: #2B0B4A;
    color: #00FFFF;
}

QListWidget {
    background-color: #12061F;
    color: #FF00FF;
    border: 2px solid #00FFFF;
    border-radius: 0px;
    outline: none;
}

QListWidget::item {
    padding: 7px;
    border: none;
}

QListWidget::item:hover {
    background-color: #2B0B4A;
    color: #00FFFF;
}

QListWidget::item:selected,
QListWidget::item:selected:!active {
    background-color: #00FFFF;
    color: #1A0B2E;
}

QSlider::groove:horizontal {
    height: 10px;
    background-color: #3A155A;
    border: 2px solid #FF00FF;
    border-radius: 0px;
}

QSlider::sub-page:horizontal {
    background-color: #FF00FF;
    border-radius: 0px;
}

QSlider::handle:horizontal {
    background-color: #FF00FF;
    border: 2px solid #00FFFF;
    width: 16px;
    margin: -6px 0;
    border-radius: 0px;
}

QComboBox {
    background-color: #240F3D;
    color: #00FFFF;
    border: 2px solid #FF00FF;
    border-radius: 0px;
    padding: 4px 8px;
}

QComboBox QAbstractItemView {
    background-color: #12061F;
    color: #00FFFF;
    border: 2px solid #FF00FF;
    selection-background-color: #00FFFF;
    selection-color: #1A0B2E;
    outline: none;
}

QStatusBar {
    background-color: #12061F;
    color: #00FFFF;
    border-top: 2px solid #FF00FF;
}

QStatusBar::item {
    border: none;
}

QScrollBar:vertical {
    background-color: #1A0B2E;
    width: 12px;
    margin: 0px;
}

QScrollBar::handle:vertical {
    background-color: #FF00FF;
    min-height: 20px;
    border-radius: 0px;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}

QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
    background: none;
}

QToolTip {
    background-color: #12061F;
    color: #00FFFF;
    border: 2px solid #FF00FF;
    padding: 4px;
}
"""


# ---------------------------------------------------------------------------
# DDLC: romance e terror, capa centralizada e seleção vermelha.
# ---------------------------------------------------------------------------
TEMA_DDLC = """
QMainWindow, QWidget {
    background-color: #FFC0CB;
    color: #4B0082;
    font-family: "Arial", "DejaVu Sans", sans-serif;
    font-size: 13px;
}

QWidget#areaPlayer {
    background-color: #FFC0CB;
}

QFrame#cabecalho {
    background-color: #FFC0CB;
    border: none;
    border-bottom: 2px solid #4B0082;
    border-radius: 0px;
}

QLabel#logo {
    color: #4B0082;
    font-size: 22px;
    font-weight: bold;
}

QLabel#relogio {
    color: #4B0082;
    background-color: #FFF0F5;
    border: 2px solid #4B0082;
    border-radius: 2px;
    padding: 4px 10px;
    font-family: "Arial", "DejaVu Sans", sans-serif;
    font-size: 13px;
    font-weight: bold;
}

QLabel#capa {
    background-color: #FFF5F7;
    border: 2px solid #4B0082;
    border-radius: 0px;
    color: #4B0082;
    font-size: 22px;
    font-weight: bold;
}

QLabel#tituloMusica {
    background: transparent;
    border: none;
    color: #4B0082;
    font-size: 24px;
    font-weight: bold;
}

QLabel#artistaMusica {
    background: transparent;
    border: none;
    color: #4B0082;
    font-size: 13px;
}

QLabel#tempo {
    background: transparent;
    border: none;
    color: #4B0082;
    min-width: 40px;
}

QLabel#tituloPainel {
    background: transparent;
    border: none;
    color: #4B0082;
    font-size: 15px;
    font-weight: bold;
}

QLabel#musicaTocando {
    background-color: #FF6961;
    color: #FFFFFF;
    border: none;
    border-radius: 0px;
    padding: 2px 6px;
    font-weight: bold;
}

QPushButton {
    background-color: #FFB6C1;
    color: #4B0082;
    border: 2px solid #4B0082;
    border-radius: 2px;
    padding: 8px 18px;
    font-family: "Arial", "DejaVu Sans", sans-serif;
    font-weight: bold;
}

QPushButton#botaoControle {
    padding: 9px 22px;
}

QPushButton#botaoAuxiliar {
    padding: 6px 12px;
}

QPushButton#botaoMinimizar {
    padding: 5px 10px;
}

QPushButton:hover,
QPushButton#botaoControle:hover,
QPushButton#botaoAuxiliar:hover,
QPushButton#botaoMinimizar:hover {
    background-color: #FFA6B9;
    color: #4B0082;
}

QPushButton:pressed,
QPushButton#botaoControle:pressed,
QPushButton#botaoAuxiliar:pressed,
QPushButton#botaoMinimizar:pressed {
    background-color: #FF6961;
    color: #FFFFFF;
}

QPushButton:disabled {
    color: #9D7BB8;
    border-color: #9D7BB8;
}

QTabWidget::pane {
    background: transparent;
    border: none;
}

QTabBar::tab {
    background-color: #FFB6C1;
    color: #4B0082;
    border: 2px solid #4B0082;
    border-bottom: none;
    padding: 8px 18px;
}

QTabBar::tab:selected {
    background-color: #4B0082;
    color: #FFFFFF;
}

QTabBar::tab:hover {
    background-color: #FFA6B9;
    color: #4B0082;
}

QListWidget {
    background-color: #FFF5F7;
    color: #4B0082;
    border: 2px solid #4B0082;
    border-radius: 0px;
    outline: none;
}

QListWidget::item {
    padding: 7px;
    border: none;
}

QListWidget::item:hover {
    background-color: #FFE4E9;
}

QListWidget::item:selected,
QListWidget::item:selected:!active {
    background-color: #FF6961;
    color: #FFFFFF;
}

QSlider::groove:horizontal {
    height: 6px;
    background-color: #E6A6B2;
    border: none;
    border-radius: 0px;
}

QSlider::sub-page:horizontal {
    background-color: #4B0082;
    border-radius: 0px;
}

QSlider::handle:horizontal {
    background-color: #4B0082;
    border: none;
    width: 14px;
    margin: -4px 0;
    border-radius: 0px;
}

QComboBox {
    background-color: #FFF5F7;
    color: #4B0082;
    border: 2px solid #4B0082;
    border-radius: 2px;
    padding: 4px 8px;
}

QComboBox QAbstractItemView {
    background-color: #FFF5F7;
    color: #4B0082;
    border: 2px solid #4B0082;
    selection-background-color: #FF6961;
    selection-color: #FFFFFF;
    outline: none;
}

QStatusBar {
    background-color: #FFC0CB;
    color: #4B0082;
    border-top: 2px solid #4B0082;
}

QStatusBar::item {
    border: none;
}

QScrollBar:vertical {
    background-color: #FFC0CB;
    width: 10px;
    margin: 0px;
}

QScrollBar::handle:vertical {
    background-color: #4B0082;
    min-height: 20px;
    border-radius: 0px;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}

QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
    background: none;
}

QToolTip {
    background-color: #FFF5F7;
    color: #4B0082;
    border: 2px solid #4B0082;
    padding: 4px;
}
"""


# ---------------------------------------------------------------------------
# Neon Synth: cyberpunk roxo, terminal e barra de progresso ciano.
# ---------------------------------------------------------------------------
TEMA_NEON_SYNTH = """
QMainWindow, QWidget {
    background-color: #0A0A14;
    color: #E0B0FF;
    font-family: "DejaVu Sans Mono", "Consolas", monospace;
    font-size: 13px;
}

QWidget#areaPlayer {
    background-color: #0A0A14;
}

QFrame#cabecalho {
    background-color: #0A0A14;
    border: none;
    border-bottom: 2px solid #E0B0FF;
    border-radius: 0px;
}

QFrame#barraControles {
    background-color: #0D0D1A;
    border: 2px solid #E0B0FF;
}

QLabel#logo {
    color: #00FFFF;
    font-size: 22px;
    font-weight: bold;
    letter-spacing: 2px;
}

QLabel#relogio {
    color: #E0B0FF;
    background-color: #0D0D1A;
    border: 2px solid #E0B0FF;
    border-radius: 4px;
    padding: 4px 10px;
    font-family: "DejaVu Sans Mono", "Consolas", monospace;
    font-size: 13px;
    font-weight: bold;
}

QLabel#capa {
    background-color: #0D0D1A;
    border: 2px solid #E0B0FF;
    border-radius: 0px;
    color: #E0B0FF;
    font-size: 20px;
    font-weight: bold;
}

QLabel#tituloMusica {
    background: transparent;
    border: none;
    color: #E0B0FF;
    font-size: 22px;
    font-weight: bold;
}

QLabel#artistaMusica {
    background: transparent;
    border: none;
    color: #00FFFF;
    font-size: 13px;
}

QLabel#tempo {
    background: transparent;
    border: none;
    color: #00FFFF;
    min-width: 40px;
}

QLabel#tituloPainel {
    background: transparent;
    border: none;
    color: #E0B0FF;
    font-weight: bold;
}

QLabel#musicaTocando {
    background-color: #00FFFF;
    color: #0A0A14;
    border: none;
    border-radius: 0px;
    padding: 2px 6px;
    font-weight: bold;
}

QPushButton {
    background-color: #0A0A14;
    color: #E0B0FF;
    border: 2px solid #E0B0FF;
    border-radius: 4px;
    padding: 8px 16px;
    font-family: "DejaVu Sans Mono", "Consolas", monospace;
    font-weight: bold;
}

QPushButton#botaoControle {
    padding: 10px 20px;
}

QPushButton#botaoAuxiliar {
    padding: 7px 14px;
}

QPushButton#botaoMinimizar {
    padding: 5px 10px;
}

QPushButton:hover,
QPushButton#botaoControle:hover,
QPushButton#botaoAuxiliar:hover,
QPushButton#botaoMinimizar:hover {
    background-color: #E0B0FF;
    color: #0A0A14;
}

QPushButton:pressed,
QPushButton#botaoControle:pressed,
QPushButton#botaoAuxiliar:pressed,
QPushButton#botaoMinimizar:pressed {
    background-color: #00FFFF;
    color: #0A0A14;
    border-color: #00FFFF;
}

QPushButton:disabled {
    color: #6A4C7A;
    border-color: #6A4C7A;
}

QTabWidget::pane {
    background: transparent;
    border: none;
}

QTabBar::tab {
    background-color: #0D0D1A;
    color: #E0B0FF;
    border: 2px solid #E0B0FF;
    border-bottom: none;
    padding: 8px 18px;
}

QTabBar::tab:selected {
    background-color: #E0B0FF;
    color: #0A0A14;
}

QTabBar::tab:hover {
    background-color: #1A1A2E;
    color: #00FFFF;
}

QListWidget {
    background-color: #0D0D1A;
    color: #E0B0FF;
    border: 2px solid #E0B0FF;
    border-radius: 4px;
    outline: none;
}

QListWidget::item {
    padding: 7px;
    border: none;
}

QListWidget::item:hover {
    background-color: #1A1A2E;
    color: #00FFFF;
}

QListWidget::item:selected,
QListWidget::item:selected:!active {
    background-color: #00FFFF;
    color: #0A0A14;
}

QSlider::groove:horizontal {
    height: 8px;
    background-color: #1A1A2E;
    border: none;
    border-radius: 0px;
}

QSlider::sub-page:horizontal {
    background-color: #00FFFF;
    border-radius: 0px;
}

QSlider::handle:horizontal {
    background-color: #00FFFF;
    border: 2px solid #E0B0FF;
    width: 16px;
    margin: -6px 0;
    border-radius: 0px;
}

QComboBox {
    background-color: #0D0D1A;
    color: #E0B0FF;
    border: 2px solid #E0B0FF;
    border-radius: 4px;
    padding: 4px 8px;
}

QComboBox QAbstractItemView {
    background-color: #0D0D1A;
    color: #E0B0FF;
    border: 2px solid #E0B0FF;
    selection-background-color: #00FFFF;
    selection-color: #0A0A14;
    outline: none;
}

QStatusBar {
    background-color: #0A0A14;
    color: #E0B0FF;
    border-top: 2px solid #E0B0FF;
}

QStatusBar::item {
    border: none;
}

QScrollBar:vertical {
    background-color: #0A0A14;
    width: 12px;
    margin: 0px;
}

QScrollBar::handle:vertical {
    background-color: #E0B0FF;
    min-height: 20px;
    border-radius: 0px;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}

QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
    background: none;
}

QToolTip {
    background-color: #0D0D1A;
    color: #E0B0FF;
    border: 2px solid #E0B0FF;
    padding: 4px;
}
"""


# ---------------------------------------------------------------------------
# Matrix: terminal verde neon, fundo preto e painéis com borda simples.
# ---------------------------------------------------------------------------
TEMA_MATRIX = """
QMainWindow, QWidget {
    background-color: #000000;
    color: #00FF00;
    font-family: "DejaVu Sans Mono", "Consolas", monospace;
    font-size: 13px;
}

QWidget#areaPlayer {
    background-color: #000000;
}

QFrame#cabecalho {
    background-color: #000000;
    border: none;
    border-bottom: 1px solid #00FF00;
    border-radius: 0px;
}

QFrame#barraControles {
    background-color: #000000;
    border: 1px solid #00FF00;
}

QLabel#logo {
    color: #00FF00;
    font-size: 22px;
    font-weight: bold;
    letter-spacing: 2px;
}

QLabel#relogio {
    color: #00FF00;
    background-color: #000000;
    border: 1px solid #00FF00;
    border-radius: 0px;
    padding: 4px 10px;
    font-family: "DejaVu Sans Mono", "Consolas", monospace;
    font-size: 13px;
    font-weight: bold;
}

QLabel#capa {
    background-color: #000000;
    border: 1px solid #00FF00;
    border-radius: 0px;
    color: #00FF00;
    font-size: 20px;
    font-weight: bold;
}

QLabel#tituloMusica {
    background: transparent;
    border: none;
    color: #00FF00;
    font-size: 22px;
    font-weight: bold;
}

QLabel#artistaMusica {
    background: transparent;
    border: none;
    color: #00FF00;
    font-size: 13px;
}

QLabel#tempo {
    background: transparent;
    border: none;
    color: #00FF00;
    min-width: 40px;
}

QLabel#tituloPainel {
    background: transparent;
    border: none;
    color: #00FF00;
    font-weight: bold;
}

QLabel#musicaTocando {
    background-color: #003B00;
    color: #00FF00;
    border: 1px solid #00FF00;
    border-radius: 0px;
    padding: 2px 6px;
    font-weight: bold;
}

QPushButton {
    background-color: #000000;
    color: #00FF00;
    border: 1px solid #00FF00;
    border-radius: 0px;
    padding: 8px 16px;
    font-family: "DejaVu Sans Mono", "Consolas", monospace;
    font-weight: bold;
}

QPushButton#botaoControle {
    padding: 10px 20px;
}

QPushButton#botaoAuxiliar {
    padding: 7px 12px;
}

QPushButton#botaoMinimizar {
    padding: 5px 10px;
}

QPushButton:hover,
QPushButton#botaoControle:hover,
QPushButton#botaoAuxiliar:hover,
QPushButton#botaoMinimizar:hover {
    background-color: #00FF00;
    color: #000000;
}

QPushButton:pressed,
QPushButton#botaoControle:pressed,
QPushButton#botaoAuxiliar:pressed,
QPushButton#botaoMinimizar:pressed {
    background-color: #008800;
    color: #000000;
}

QPushButton:disabled {
    color: #006600;
    border-color: #006600;
}

QTabWidget::pane {
    background: transparent;
    border: none;
}

QTabBar::tab {
    background-color: #000000;
    color: #00FF00;
    border: 1px solid #00FF00;
    border-bottom: none;
    padding: 7px 16px;
}

QTabBar::tab:selected {
    background-color: #00FF00;
    color: #000000;
}

QTabBar::tab:hover {
    background-color: #003B00;
    color: #00FF00;
}

QListWidget {
    background-color: #000000;
    color: #00FF00;
    border: 1px solid #00FF00;
    border-radius: 0px;
    outline: none;
}

QListWidget::item {
    padding: 7px;
    border: none;
}

QListWidget::item:hover {
    background-color: #003B00;
    color: #00FF00;
}

QListWidget::item:selected,
QListWidget::item:selected:!active {
    background-color: #00FF00;
    color: #000000;
}

QSlider::groove:horizontal {
    height: 4px;
    background-color: #002200;
    border: 1px solid #00FF00;
    border-radius: 0px;
}

QSlider::sub-page:horizontal {
    background-color: #00FF00;
    border-radius: 0px;
}

QSlider::handle:horizontal {
    background-color: #00FF00;
    border: none;
    width: 12px;
    margin: -4px 0;
    border-radius: 0px;
}

QComboBox {
    background-color: #000000;
    color: #00FF00;
    border: 1px solid #00FF00;
    border-radius: 0px;
    padding: 4px 8px;
}

QComboBox QAbstractItemView {
    background-color: #000000;
    color: #00FF00;
    border: 1px solid #00FF00;
    selection-background-color: #00FF00;
    selection-color: #000000;
    outline: none;
}

QStatusBar {
    background-color: #000000;
    color: #00FF00;
    border-top: 1px solid #00FF00;
}

QStatusBar::item {
    border: none;
}

QScrollBar:vertical {
    background-color: #000000;
    width: 10px;
    margin: 0px;
}

QScrollBar::handle:vertical {
    background-color: #00FF00;
    min-height: 20px;
    border-radius: 0px;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}

QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
    background: none;
}

QToolTip {
    background-color: #000000;
    color: #00FF00;
    border: 1px solid #00FF00;
    padding: 4px;
}
"""


# ---------------------------------------------------------------------------
# LCD: carcaça de Game Boy, verde-oliva e painéis pretos com borda grossa.
# ---------------------------------------------------------------------------
TEMA_LCD = """
QMainWindow, QWidget {
    background-color: #8bac0f;
    color: #000000;
    font-family: "Courier New", "Liberation Mono", "DejaVu Sans Mono", monospace;
    font-size: 13px;
}

QWidget#areaPlayer {
    background-color: #8bac0f;
}

QFrame#cabecalho {
    background-color: #8bac0f;
    border: none;
    border-bottom: 4px solid #000000;
    border-radius: 0px;
}

QFrame#barraControles {
    background-color: #8bac0f;
    border: 4px solid #000000;
}

QLabel#logo {
    color: #000000;
    font-size: 22px;
    font-weight: bold;
    letter-spacing: 2px;
}

QLabel#relogio {
    color: #000000;
    background-color: #8bac0f;
    border: 4px solid #000000;
    border-radius: 0px;
    padding: 2px 8px;
    font-family: "Courier New", "Liberation Mono", "DejaVu Sans Mono", monospace;
    font-size: 13px;
    font-weight: bold;
}

QLabel#capa {
    background-color: #000000;
    border: 4px solid #000000;
    border-radius: 0px;
    color: #8bac0f;
    font-size: 20px;
    font-weight: bold;
}

QLabel#tituloMusica {
    background: transparent;
    border: none;
    color: #000000;
    font-size: 22px;
    font-weight: bold;
}

QLabel#artistaMusica {
    background: transparent;
    border: none;
    color: #000000;
    font-size: 13px;
}

QLabel#tempo {
    background: transparent;
    border: none;
    color: #000000;
    min-width: 40px;
}

QLabel#tituloPainel {
    background: transparent;
    border: none;
    color: #000000;
    font-weight: bold;
}

QLabel#musicaTocando {
    background-color: #000000;
    color: #00FF00;
    border: 2px solid #000000;
    border-radius: 0px;
    padding: 2px 6px;
    font-weight: bold;
}

QPushButton {
    background-color: #8bac0f;
    color: #000000;
    border: 4px solid #000000;
    border-radius: 0px;
    padding: 6px 14px;
    font-family: "Courier New", "Liberation Mono", "DejaVu Sans Mono", monospace;
    font-weight: bold;
}

QPushButton#botaoControle {
    padding: 7px 16px;
}

QPushButton#botaoAuxiliar {
    padding: 5px 10px;
}

QPushButton#botaoMinimizar {
    padding: 4px 8px;
}

QPushButton:hover,
QPushButton#botaoControle:hover,
QPushButton#botaoAuxiliar:hover,
QPushButton#botaoMinimizar:hover {
    background-color: #A3C414;
    color: #000000;
}

QPushButton:pressed,
QPushButton#botaoControle:pressed,
QPushButton#botaoAuxiliar:pressed,
QPushButton#botaoMinimizar:pressed {
    background-color: #000000;
    color: #8bac0f;
}

QPushButton:disabled {
    color: #556B2F;
    border-color: #556B2F;
}

QTabWidget::pane {
    background: transparent;
    border: none;
}

QTabBar::tab {
    background-color: #8bac0f;
    color: #000000;
    border: 4px solid #000000;
    border-bottom: none;
    padding: 5px 12px;
}

QTabBar::tab:selected {
    background-color: #000000;
    color: #8bac0f;
}

QTabBar::tab:hover {
    background-color: #A3C414;
    color: #000000;
}

QListWidget {
    background-color: #000000;
    color: #8bac0f;
    border: 4px solid #000000;
    border-radius: 0px;
    outline: none;
}

QListWidget::item {
    padding: 7px;
    border: none;
}

QListWidget::item:hover {
    background-color: #003300;
    color: #00FF00;
}

QListWidget::item:selected,
QListWidget::item:selected:!active {
    background-color: #000000;
    color: #00FF00;
}

QSlider::groove:horizontal {
    height: 10px;
    background-color: #556B2F;
    border: 4px solid #000000;
    border-radius: 0px;
}

QSlider::sub-page:horizontal {
    background-color: #000000;
    border-radius: 0px;
}

QSlider::handle:horizontal {
    background-color: #000000;
    border: none;
    width: 16px;
    margin: -6px 0;
    border-radius: 0px;
}

QComboBox {
    background-color: #8bac0f;
    color: #000000;
    border: 4px solid #000000;
    border-radius: 0px;
    padding: 2px 8px;
}

QComboBox QAbstractItemView {
    background-color: #000000;
    color: #8bac0f;
    border: 4px solid #000000;
    selection-background-color: #000000;
    selection-color: #00FF00;
    outline: none;
}

QStatusBar {
    background-color: #8bac0f;
    color: #000000;
    border-top: 4px solid #000000;
}

QStatusBar::item {
    border: none;
}

QScrollBar:vertical {
    background-color: #8bac0f;
    width: 12px;
    margin: 0px;
}

QScrollBar::handle:vertical {
    background-color: #000000;
    min-height: 20px;
    border-radius: 0px;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}

QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
    background: none;
}

QToolTip {
    background-color: #000000;
    color: #00FF00;
    border: 2px solid #8bac0f;
    padding: 4px;
} 
"""
# ---------------------------------------------------------------------------
# Red Blood: fundo preto e cinza muito escuro, com textos em vermelho sangue e botões vermelhos vivos.
# ---------------------------------------------------------------------------
TEMA_RedBlood = """
	QMainWindow {
		background-color: #0a0a0a; /* Preto quase puro */
	}
	QWidget {
		color: #ff3333; /* Vermelho sangue para os textos */
		font-family: 'Courier New'; /* Fonte estilo terminal */
		font-size: 14px
	}
	QListWidget {
		background-color: #1a0000; /* Vermelho muito escuro quase preto */
		border: 14px solid #ff0000;
		padding: 5px;
	}
	QListWidget::item:selected {
		background-color: #8b0000; /* Vermelho escuro para a música selecionada */
		color: #ffffff
	}
	QPushButton {
		background-color: #330000;
		border: 1px solid #ff0000;
		color: #ff3333;
		padding: 5px 10px;
		border-radius: 2px;
	}
	QPushButton:hover {
		background-color: #ff0000;
		color: #000000; /*Texto preto no botão vermelho para dar contraste */
	}
	QSlider::groove:horizontal {
		border: 1px solid #ff0000;
		height: 8px;
		background: #1a0000;
	}
	QSlider::handle:horizontal {
		background: #ff0000;
		width: 12px;
		margin: -2px 0;
	}
	QLabel {
		color: #ff3333;
	}
"""
	# Dicionário usado pela interface para trocar de tema pelo nome.
TEMAS = {
    "Bocchi": TEMA_BOCCHI,
    "Oyasumi Punpun": TEMA_PUNPUN,
    "Hotline Miami": TEMA_HOTLINE,
    "DDLC": TEMA_DDLC,
    "Neon Synth": TEMA_NEON_SYNTH,
    "Matrix": TEMA_MATRIX,
    "LCD": TEMA_LCD,
    "Red Blood": TEMA_RedBlood,
}


def obter_tema(nome: str) -> str:
    """Retorna o CSS do tema pedido ou o tema Bocchi como padrão."""
    return TEMAS.get(nome, TEMA_BOCCHI)
