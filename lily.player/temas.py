"""
Temas visuais da Lily.

Cada tema é uma string de folha de estilo (QSS) aplicada na janela
principal. Para adicionar um tema novo, basta criar outra constante e
registrá-la no dicionário TEMAS.

Regra de design: cada tema usa apenas a sua própria paleta de cores. O
acabamento (gradientes, brilhos, bordas em camadas, tipografia) é construído
combinando essas mesmas cores entre si, sem introduzir matizes novos.
"""

# ---------------------------------------------------------------------------
# Bocchi: modo noturno fofo, adesivos pontilhados e botões-chiclete.
# ---------------------------------------------------------------------------
TEMA_BOCCHI = """
QMainWindow, QWidget {
    color: #F5EDF0;
    font-family: "DejaVu Sans", "Segoe UI", "Arial", sans-serif;
    font-size: 13px;
}

QWidget#areaPlayer {
    background: transparent;
}

QFrame#cabecalho {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #3A2430, stop:1 #2B1B24);
    border: none;
    border-bottom: 2px dotted #D89AAF;
    border-radius: 0px;
}

QFrame#barraControles {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #3A2430, stop:1 #24161E);
    border: 2px dotted #D89AAF;
    border-radius: 16px;
}

QLabel#logo {
    color: #FFB6C1;
    font-size: 22px;
    font-weight: bold;
    letter-spacing: 3px;
}

QLabel#relogio {
    color: #F5EDF0;
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #4A2E3B, stop:1 #3A2430);
    border: 2px dotted #D89AAF;
    border-radius: 12px;
    padding: 4px 12px;
    font-family: "DejaVu Sans", "Segoe UI", "Arial", sans-serif;
    font-size: 13px;
    font-weight: bold;
}

QLabel#capa {
    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1,
        stop:0 #3A2430, stop:1 #24161E);
    border: 3px dotted #D89AAF;
    border-radius: 16px;
    color: #FFB6C1;
    font-size: 24px;
    font-weight: bold;
}

QLabel#tituloMusica {
    background: transparent;
    border: none;
    color: #FFF5F5;
    font-size: 24px;
    font-weight: bold;
    letter-spacing: 1px;
}

QLabel#artistaMusica {
    background: transparent;
    border: none;
    color: #D89AAF;
    font-size: 14px;
    font-weight: bold;
}

QLabel#tempo {
    background: transparent;
    border: none;
    color: #D89AAF;
    min-width: 40px;
    font-weight: bold;
}

QLabel#tituloPainel {
    background: transparent;
    border: none;
    color: #FFB6C1;
    font-size: 15px;
    font-weight: bold;
    letter-spacing: 1px;
}

QLabel#musicaTocando {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #8E4F68, stop:1 #4A2E3B);
    color: #FFF5F5;
    border: 2px dotted #D89AAF;
    border-radius: 8px;
    padding: 2px 8px;
    font-weight: bold;
}

QPushButton {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #FFB6C1, stop:1 #FF9EB5);
    color: #2B1B24;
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

QPushButton#botaoMinimizar, QPushButton#botaoApoio {
    border-radius: 12px;
    padding: 6px 12px;
    font-size: 12px;
}

QPushButton:hover,
QPushButton#botaoControle:hover,
QPushButton#botaoAuxiliar:hover,
QPushButton#botaoMinimizar:hover, QPushButton#botaoApoio:hover {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #FF9EB5, stop:1 #FF8FAB);
    border-color: #FF8FAB;
    color: #2B1B24;
}

QPushButton:pressed,
QPushButton#botaoControle:pressed,
QPushButton#botaoAuxiliar:pressed,
QPushButton#botaoMinimizar:pressed, QPushButton#botaoApoio:pressed {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #FF8FAB, stop:1 #8E4F68);
    color: #FFF5F5;
}

QPushButton:disabled {
    background-color: #3A2430;
    color: #C9A7B4;
    border-color: #C9A7B4;
}

QTabWidget::pane {
    background: transparent;
    border: none;
}

QTabBar::tab {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #3A2430, stop:1 #24161E);
    color: #F5EDF0;
    border: 2px dotted #D89AAF;
    border-bottom: none;
    border-top-left-radius: 12px;
    border-top-right-radius: 12px;
    padding: 7px 18px;
}

QTabBar::tab:selected {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #8E4F68, stop:1 #4A2E3B);
    color: #FFF5F5;
}

QTabBar::tab:hover:!selected {
    background-color: #4A2E3B;
    color: #FFB6C1;
}

QListWidget {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #3E2723, stop:1 #24161E);
    color: #F5EDF0;
    border: 3px dotted #D89AAF;
    border-radius: 14px;
    outline: none;
    padding: 4px;
}

QListWidget::item {
    padding: 7px;
    border: none;
    border-radius: 8px;
}

QListWidget::item:hover {
    background-color: #4A2E3B;
    color: #FFB6C1;
}

QListWidget::item:selected,
QListWidget::item:selected:!active {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #8E4F68, stop:1 #4A2E3B);
    color: #FFF5F5;
}

QSlider::groove:horizontal {
    height: 8px;
    background-color: #3A2430;
    border: 2px dotted #D89AAF;
    border-radius: 4px;
}

QSlider::sub-page:horizontal {
    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
        stop:0 #8E4F68, stop:1 #FFB6C1);
    border-radius: 4px;
}

QSlider::handle:horizontal {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #FFF5F5, stop:1 #FFB6C1);
    border: 2px solid #8E4F68;
    width: 18px;
    margin: -7px 0;
    border-radius: 9px;
}

QComboBox {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #4A2E3B, stop:1 #3A2430);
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
    color: #D89AAF;
    border-top: 2px dotted #D89AAF;
}

QStatusBar::item {
    border: none;
}

QScrollBar:vertical {
    background-color: #24161E;
    width: 12px;
    margin: 2px;
}

QScrollBar::handle:vertical {
    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
        stop:0 #8E4F68, stop:1 #FFB6C1);
    min-height: 24px;
    border-radius: 6px;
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
# Oyasumi Punpun: melancólico, monoespaçado e com muito espaço vazio.
# Minimalismo tratado como estilo: hairlines, letter-spacing e abas sublinhadas.
# ---------------------------------------------------------------------------
TEMA_PUNPUN = """
QMainWindow, QWidget {
    color: #EEEEAA;
    font-family: "Courier New", "Consolas", monospace;
    font-size: 13px;
}

QWidget#areaPlayer {
    background: transparent;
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
    letter-spacing: 6px;
}

QLabel#relogio {
    color: #EEEEAA;
    background-color: #000000;
    border: 1px solid #333333;
    border-radius: 0px;
    padding: 4px 10px;
    font-family: "Courier New", "Consolas", monospace;
    font-size: 13px;
    letter-spacing: 2px;
}

QLabel#capa {
    background-color: #111111;
    border: 1px solid #FFFFFF;
    border-radius: 0px;
    color: #666666;
    font-size: 22px;
}

QLabel#tituloMusica {
    background: transparent;
    border: none;
    color: #FFFFFF;
    font-size: 24px;
    font-weight: bold;
    letter-spacing: 1px;
}

QLabel#artistaMusica {
    background: transparent;
    border: none;
    color: #A0B0A0;
    font-size: 14px;
    letter-spacing: 2px;
}

QLabel#tempo {
    background: transparent;
    border: none;
    color: #666666;
    min-width: 40px;
    letter-spacing: 1px;
}

QLabel#tituloPainel {
    background: transparent;
    border: none;
    color: #A0B0A0;
    font-size: 15px;
    font-weight: bold;
    letter-spacing: 3px;
}

QLabel#musicaTocando {
    background-color: #EEEEAA;
    color: #000000;
    border: none;
    border-radius: 0px;
    padding: 2px 8px;
    font-weight: bold;
    letter-spacing: 1px;
}

QPushButton {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #1A1A1A, stop:1 #000000);
    color: #FFFFFF;
    border: 1px solid #FFFFFF;
    border-radius: 0px;
    padding: 6px 12px;
    font-family: "Courier New", "Consolas", monospace;
    letter-spacing: 1px;
}

QPushButton#botaoControle {
    padding: 4px 8px;
    font-size: 12px;
}

QPushButton#botaoAuxiliar {
    padding: 5px 10px;
}

QPushButton#botaoMinimizar, QPushButton#botaoApoio {
    padding: 4px 10px;
}

QPushButton:hover,
QPushButton#botaoControle:hover,
QPushButton#botaoAuxiliar:hover,
QPushButton#botaoMinimizar:hover, QPushButton#botaoApoio:hover {
    background-color: #111111;
    border-color: #EEEEAA;
    color: #EEEEAA;
}

QPushButton:pressed,
QPushButton#botaoControle:pressed,
QPushButton#botaoAuxiliar:pressed,
QPushButton#botaoMinimizar:pressed, QPushButton#botaoApoio:pressed {
    background-color: #FFFFFF;
    color: #000000;
}

QPushButton:disabled {
    background-color: #000000;
    color: #666666;
    border-color: #666666;
}

QTabWidget::pane {
    background: transparent;
    border: none;
}

QTabBar::tab {
    background-color: #000000;
    color: #666666;
    border: none;
    border-bottom: 1px solid #333333;
    padding: 8px 18px;
    font-family: "Courier New", "Consolas", monospace;
    letter-spacing: 2px;
}

QTabBar::tab:selected {
    color: #EEEEAA;
    border-bottom: 2px solid #FFFFFF;
}

QTabBar::tab:hover:!selected {
    color: #FFFFFF;
}

QListWidget {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #111111, stop:1 #000000);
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
    border: 1px solid #666666;
    border-radius: 0px;
}

QSlider::sub-page:horizontal {
    background-color: #FFFFFF;
    border-radius: 0px;
}

QSlider::handle:horizontal {
    background-color: #FFFFFF;
    border: 1px solid #000000;
    width: 10px;
    margin: -4px 0;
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
    color: #A0B0A0;
    border-top: 1px solid #333333;
}

QStatusBar::item {
    border: none;
}

QScrollBar:vertical {
    background-color: #000000;
    width: 10px;
    margin: 0px;
    border-left: 1px solid #333333;
}

QScrollBar::handle:vertical {
    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
        stop:0 #666666, stop:1 #333333);
    min-height: 24px;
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
# Hotline Miami: neon ácido, monoespaçado, bordas grossas e gradiente ciano↔magenta.
# ---------------------------------------------------------------------------
TEMA_HOTLINE = """
QMainWindow, QWidget {
    color: #FF00FF;
    font-family: "DejaVu Sans Mono", "Consolas", monospace;
    font-size: 13px;
}

QWidget#areaPlayer {
    background: transparent;
}

QFrame#cabecalho {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #240F3D, stop:1 #1A0B2E);
    border: none;
    border-bottom: 2px solid #00FFFF;
    border-radius: 0px;
}

QFrame#barraControles {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #240F3D, stop:1 #12061F);
    border: 2px solid #FF00FF;
}

QFrame#topoHotline {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #240F3D, stop:1 #12061F);
    border: 4px solid #00FFFF;
    border-radius: 0px;
}

QFrame#barraHotlineArcade {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #1A0B2E, stop:1 #12061F);
    border: 4px solid #00FFFF;
    border-radius: 0px;
}

QFrame#barraHotlineArcade QPushButton#botaoControle {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #3A155A, stop:1 #240F3D);
    color: #00FFFF;
    border: 4px solid #FF00FF;
    border-radius: 0px;
    padding: 8px 18px;
    font-size: 20px;
    font-weight: bold;
}

QFrame#barraHotlineArcade QPushButton#botaoControle:hover {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #FF00FF, stop:1 #2B0B4A);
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
    letter-spacing: 1px;
}

QLabel#tituloHotlinePainel {
    background: transparent;
    border: none;
    color: #00FFFF;
    font-weight: bold;
    letter-spacing: 1px;
}

QComboBox#comboPlaylistHotline {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #240F3D, stop:1 #12061F);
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
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #240F3D, stop:1 #12061F);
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

QWidget#paginaHotline QTabBar::tab:hover:!selected {
    background-color: #FF00FF;
    color: #1A0B2E;
}

QWidget#paginaHotline QListWidget {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #1A0B2E, stop:1 #12061F);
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
    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
        stop:0 #FF00FF, stop:1 #00FFFF);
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
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #240F3D, stop:1 #12061F);
    border: 2px solid #FF00FF;
    border-radius: 0px;
    padding: 4px 10px;
    font-family: "DejaVu Sans Mono", "Consolas", monospace;
    font-size: 13px;
    font-weight: bold;
}

QLabel#capa {
    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1,
        stop:0 #240F3D, stop:1 #12061F);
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
    letter-spacing: 1px;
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
    font-weight: bold;
}

QLabel#tituloPainel {
    background: transparent;
    border: none;
    color: #00FFFF;
    font-weight: bold;
    letter-spacing: 1px;
}

QLabel#musicaTocando {
    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
        stop:0 #FF00FF, stop:1 #00FFFF);
    color: #1A0B2E;
    border: none;
    border-radius: 0px;
    padding: 2px 6px;
    font-weight: bold;
}

QPushButton {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #3A155A, stop:1 #240F3D);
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

QPushButton#botaoMinimizar, QPushButton#botaoApoio {
    padding: 5px 10px;
}

QPushButton:hover,
QPushButton#botaoControle:hover,
QPushButton#botaoAuxiliar:hover,
QPushButton#botaoMinimizar:hover, QPushButton#botaoApoio:hover {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #FF00FF, stop:1 #2B0B4A);
    color: #1A0B2E;
}

QPushButton:pressed,
QPushButton#botaoControle:pressed,
QPushButton#botaoAuxiliar:pressed,
QPushButton#botaoMinimizar:pressed, QPushButton#botaoApoio:pressed {
    background-color: #00FFFF;
    color: #1A0B2E;
}

QPushButton:disabled {
    background-color: #12061F;
    color: #7A3D8F;
    border-color: #7A3D8F;
}

QTabWidget::pane {
    background: transparent;
    border: none;
}

QTabBar::tab {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #240F3D, stop:1 #12061F);
    color: #00FFFF;
    border: 2px solid #FF00FF;
    border-bottom: none;
    padding: 8px 18px;
}

QTabBar::tab:selected {
    background-color: #FF00FF;
    color: #1A0B2E;
}

QTabBar::tab:hover:!selected {
    background-color: #2B0B4A;
    color: #00FFFF;
}

QListWidget {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #1A0B2E, stop:1 #12061F);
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
    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
        stop:0 #00FFFF, stop:1 #FF00FF);
    color: #1A0B2E;
}

QSlider::groove:horizontal {
    height: 10px;
    background-color: #3A155A;
    border: 2px solid #FF00FF;
    border-radius: 0px;
}

QSlider::sub-page:horizontal {
    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
        stop:0 #FF00FF, stop:1 #00FFFF);
    border-radius: 0px;
}

QSlider::handle:horizontal {
    background-color: #00FFFF;
    border: 2px solid #FF00FF;
    width: 16px;
    margin: -6px 0;
    border-radius: 0px;
}

QComboBox {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #240F3D, stop:1 #12061F);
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
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #FF00FF, stop:1 #7A3D8F);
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
# DDLC: romance e terror, capa centralizada, botões-chiclete e seleção coral.
# ---------------------------------------------------------------------------
TEMA_DDLC = """
QMainWindow, QWidget {
    color: #4B0082;
    font-family: "Arial", "DejaVu Sans", sans-serif;
    font-size: 13px;
}

QWidget#areaPlayer {
    background: transparent;
}

QFrame#cabecalho {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #FFF0F5, stop:1 #FFC0CB);
    border: none;
    border-bottom: 2px solid #4B0082;
    border-radius: 0px;
}

QLabel#logo {
    color: #4B0082;
    font-size: 22px;
    font-weight: bold;
    letter-spacing: 2px;
}

QLabel#relogio {
    color: #4B0082;
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #FFFFFF, stop:1 #FFF0F5);
    border: 2px solid #4B0082;
    border-radius: 4px;
    padding: 4px 10px;
    font-family: "Arial", "DejaVu Sans", sans-serif;
    font-size: 13px;
    font-weight: bold;
}

QLabel#capa {
    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1,
        stop:0 #FFF5F7, stop:1 #FFE4E9);
    border: 2px solid #4B0082;
    border-radius: 6px;
    color: #9D7BB8;
    font-size: 22px;
    font-weight: bold;
}

QLabel#tituloMusica {
    background: transparent;
    border: none;
    color: #4B0082;
    font-size: 24px;
    font-weight: bold;
    letter-spacing: 1px;
}

QLabel#artistaMusica {
    background: transparent;
    border: none;
    color: #FF6961;
    font-size: 13px;
    font-weight: bold;
}

QLabel#tempo {
    background: transparent;
    border: none;
    color: #9D7BB8;
    min-width: 40px;
    font-weight: bold;
}

QLabel#tituloPainel {
    background: transparent;
    border: none;
    color: #4B0082;
    font-size: 15px;
    font-weight: bold;
    letter-spacing: 1px;
}

QLabel#musicaTocando {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #FF6961, stop:1 #E6A6B2);
    color: #FFFFFF;
    border: none;
    border-radius: 4px;
    padding: 2px 8px;
    font-weight: bold;
}

QPushButton {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #FFFFFF, stop:0.5 #FFB6C1, stop:1 #FFA6B9);
    color: #4B0082;
    border: 2px solid #4B0082;
    border-radius: 4px;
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

QPushButton#botaoMinimizar, QPushButton#botaoApoio {
    padding: 5px 10px;
}

QPushButton:hover,
QPushButton#botaoControle:hover,
QPushButton#botaoAuxiliar:hover,
QPushButton#botaoMinimizar:hover, QPushButton#botaoApoio:hover {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #FFC0CB, stop:1 #FFA6B9);
    color: #4B0082;
}

QPushButton:pressed,
QPushButton#botaoControle:pressed,
QPushButton#botaoAuxiliar:pressed,
QPushButton#botaoMinimizar:pressed, QPushButton#botaoApoio:pressed {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #FF6961, stop:1 #E6A6B2);
    color: #FFFFFF;
}

QPushButton:disabled {
    background-color: #FFF0F5;
    color: #9D7BB8;
    border-color: #9D7BB8;
}

QTabWidget::pane {
    background: transparent;
    border: none;
}

QTabBar::tab {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #FFFFFF, stop:1 #FFB6C1);
    color: #4B0082;
    border: 2px solid #4B0082;
    border-bottom: none;
    border-top-left-radius: 6px;
    border-top-right-radius: 6px;
    padding: 8px 18px;
}

QTabBar::tab:selected {
    background-color: #4B0082;
    color: #FFFFFF;
}

QTabBar::tab:hover:!selected {
    background-color: #FFA6B9;
    color: #4B0082;
}

QListWidget {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #FFFFFF, stop:1 #FFF5F7);
    color: #4B0082;
    border: 2px solid #4B0082;
    border-radius: 6px;
    outline: none;
}

QListWidget::item {
    padding: 7px;
    border: none;
    border-radius: 4px;
}

QListWidget::item:hover {
    background-color: #FFE4E9;
    color: #4B0082;
}

QListWidget::item:selected,
QListWidget::item:selected:!active {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #FF6961, stop:1 #E6A6B2);
    color: #FFFFFF;
}

QSlider::groove:horizontal {
    height: 6px;
    background-color: #E6A6B2;
    border: none;
    border-radius: 3px;
}

QSlider::sub-page:horizontal {
    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
        stop:0 #9D7BB8, stop:1 #4B0082);
    border-radius: 3px;
}

QSlider::handle:horizontal {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #FFFFFF, stop:1 #FFB6C1);
    border: 2px solid #4B0082;
    width: 16px;
    margin: -6px 0;
    border-radius: 9px;
}

QComboBox {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #FFFFFF, stop:1 #FFF5F7);
    color: #4B0082;
    border: 2px solid #4B0082;
    border-radius: 4px;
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

/* Itens da lista de temas com cor explícita: a regra geral de QWidget
   vencia o selection-color e o item destacado ficava ilegível. */
QComboBox QAbstractItemView::item {
    color: #4B0082;
    padding: 3px 6px;
}

QComboBox QAbstractItemView::item:selected,
QComboBox QAbstractItemView::item:selected:!active,
QComboBox QAbstractItemView::item:hover {
    background-color: #FF6961;
    color: #FFFFFF;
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
    width: 12px;
    margin: 2px;
}

QScrollBar::handle:vertical {
    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
        stop:0 #4B0082, stop:1 #9D7BB8);
    min-height: 24px;
    border-radius: 6px;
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
# Neon Synth: cyberpunk roxo, terminal e gradientes lavanda↔ciano.
# ---------------------------------------------------------------------------
TEMA_NEON_SYNTH = """
QMainWindow, QWidget {
    color: #E0B0FF;
    font-family: "DejaVu Sans Mono", "Consolas", monospace;
    font-size: 13px;
}

QWidget#areaPlayer {
    background: transparent;
}

QFrame#cabecalho {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #0D0D1A, stop:1 #0A0A14);
    border: none;
    border-bottom: 2px solid #E0B0FF;
    border-radius: 0px;
}

QFrame#barraControles {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #0D0D1A, stop:1 #1A1A2E);
    border: 2px solid #E0B0FF;
    border-radius: 6px;
}

QLabel#logo {
    color: #00FFFF;
    font-size: 22px;
    font-weight: bold;
    letter-spacing: 3px;
}

QLabel#relogio {
    color: #E0B0FF;
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #1A1A2E, stop:1 #0D0D1A);
    border: 2px solid #E0B0FF;
    border-radius: 4px;
    padding: 4px 10px;
    font-family: "DejaVu Sans Mono", "Consolas", monospace;
    font-size: 13px;
    font-weight: bold;
}

QLabel#capa {
    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1,
        stop:0 #1A1A2E, stop:1 #0D0D1A);
    border: 2px solid #E0B0FF;
    border-radius: 4px;
    color: #00FFFF;
    font-size: 20px;
    font-weight: bold;
}

QLabel#tituloMusica {
    background: transparent;
    border: none;
    color: #E0B0FF;
    font-size: 22px;
    font-weight: bold;
    letter-spacing: 1px;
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
    font-weight: bold;
}

QLabel#tituloPainel {
    background: transparent;
    border: none;
    color: #E0B0FF;
    font-weight: bold;
    letter-spacing: 1px;
}

QLabel#musicaTocando {
    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
        stop:0 #00FFFF, stop:1 #E0B0FF);
    color: #0A0A14;
    border: none;
    border-radius: 4px;
    padding: 2px 6px;
    font-weight: bold;
}

QPushButton {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #1A1A2E, stop:1 #0A0A14);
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

QPushButton#botaoMinimizar, QPushButton#botaoApoio {
    padding: 5px 10px;
}

QPushButton:hover,
QPushButton#botaoControle:hover,
QPushButton#botaoAuxiliar:hover,
QPushButton#botaoMinimizar:hover, QPushButton#botaoApoio:hover {
    background-color: #E0B0FF;
    color: #0A0A14;
}

QPushButton:pressed,
QPushButton#botaoControle:pressed,
QPushButton#botaoAuxiliar:pressed,
QPushButton#botaoMinimizar:pressed, QPushButton#botaoApoio:pressed {
    background-color: #00FFFF;
    color: #0A0A14;
    border-color: #00FFFF;
}

QPushButton:disabled {
    background-color: #0D0D1A;
    color: #6A4C7A;
    border-color: #6A4C7A;
}

QTabWidget::pane {
    background: transparent;
    border: none;
}

QTabBar::tab {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #1A1A2E, stop:1 #0D0D1A);
    color: #E0B0FF;
    border: 2px solid #E0B0FF;
    border-bottom: none;
    border-top-left-radius: 4px;
    border-top-right-radius: 4px;
    padding: 8px 18px;
}

QTabBar::tab:selected {
    background-color: #E0B0FF;
    color: #0A0A14;
}

QTabBar::tab:hover:!selected {
    background-color: #1A1A2E;
    color: #00FFFF;
}

QListWidget {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #0D0D1A, stop:1 #0A0A14);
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
    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
        stop:0 #00FFFF, stop:1 #E0B0FF);
    color: #0A0A14;
}

QSlider::groove:horizontal {
    height: 8px;
    background-color: #1A1A2E;
    border: none;
    border-radius: 4px;
}

QSlider::sub-page:horizontal {
    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
        stop:0 #E0B0FF, stop:1 #00FFFF);
    border-radius: 4px;
}

QSlider::handle:horizontal {
    background-color: #00FFFF;
    border: 2px solid #E0B0FF;
    width: 16px;
    margin: -6px 0;
    border-radius: 8px;
}

QComboBox {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #1A1A2E, stop:1 #0D0D1A);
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
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #E0B0FF, stop:1 #6A4C7A);
    min-height: 20px;
    border-radius: 4px;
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
# Matrix: terminal verde fosforescente, fundo preto com brilho sutil.
# ---------------------------------------------------------------------------
TEMA_MATRIX = """
QMainWindow, QWidget {
    color: #00FF00;
    font-family: "DejaVu Sans Mono", "Consolas", monospace;
    font-size: 13px;
}

QWidget#areaPlayer {
    background: transparent;
}

QFrame#cabecalho {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #002200, stop:1 #000000);
    border: none;
    border-bottom: 1px solid #00FF00;
    border-radius: 0px;
}

QFrame#barraControles {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #002200, stop:1 #000000);
    border: 1px solid #00FF00;
}

QLabel#logo {
    color: #00FF00;
    font-size: 22px;
    font-weight: bold;
    letter-spacing: 3px;
}

QLabel#relogio {
    color: #00FF00;
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #002200, stop:1 #000000);
    border: 1px solid #00FF00;
    border-radius: 0px;
    padding: 4px 10px;
    font-family: "DejaVu Sans Mono", "Consolas", monospace;
    font-size: 13px;
    font-weight: bold;
}

QLabel#capa {
    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1,
        stop:0 #002200, stop:1 #000000);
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
    font-size: 14px;
    font-weight: bold;
    letter-spacing: 1px;
}

QLabel#artistaMusica {
    background: transparent;
    border: none;
    color: #008800;
    font-size: 13px;
}

QLabel#tempo {
    background: transparent;
    border: none;
    color: #008800;
    min-width: 40px;
    font-weight: bold;
}

QLabel#tituloPainel {
    background: transparent;
    border: none;
    color: #00FF00;
    font-weight: bold;
    letter-spacing: 1px;
}

QLabel#musicaTocando {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #006600, stop:1 #003B00);
    color: #00FF00;
    border: 1px solid #00FF00;
    border-radius: 0px;
    padding: 2px 6px;
    font-weight: bold;
}

QPushButton {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #003B00, stop:1 #000000);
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

QPushButton#botaoMinimizar, QPushButton#botaoApoio {
    padding: 5px 10px;
}

QPushButton:hover,
QPushButton#botaoControle:hover,
QPushButton#botaoAuxiliar:hover,
QPushButton#botaoMinimizar:hover, QPushButton#botaoApoio:hover {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #00FF00, stop:1 #008800);
    color: #000000;
}

QPushButton:pressed,
QPushButton#botaoControle:pressed,
QPushButton#botaoAuxiliar:pressed,
QPushButton#botaoMinimizar:pressed, QPushButton#botaoApoio:pressed {
    background-color: #008800;
    color: #000000;
}

QPushButton:disabled {
    background-color: #000000;
    color: #006600;
    border-color: #006600;
}

QTabWidget::pane {
    background: transparent;
    border: none;
}

QTabBar::tab {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #003B00, stop:1 #000000);
    color: #00FF00;
    border: 1px solid #00FF00;
    border-bottom: none;
    padding: 7px 16px;
}

QTabBar::tab:selected {
    background-color: #00FF00;
    color: #000000;
}

QTabBar::tab:hover:!selected {
    background-color: #003B00;
    color: #00FF00;
}

QListWidget {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #000000, stop:1 #002200);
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
    border: 1px solid #006600;
    border-radius: 0px;
}

QSlider::sub-page:horizontal {
    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
        stop:0 #006600, stop:1 #00FF00);
    border-radius: 0px;
}

QSlider::handle:horizontal {
    background-color: #00FF00;
    border: 1px solid #008800;
    width: 12px;
    margin: -5px 0;
    border-radius: 0px;
}

QComboBox {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #003B00, stop:1 #000000);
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
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #00FF00, stop:1 #006600);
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
# LCD: carcaça de Game Boy, verde-oliva e tela preta com brilho verde.
# ---------------------------------------------------------------------------
TEMA_LCD = """
QMainWindow, QWidget {
    color: #000000;
    font-family: "Courier New", "Liberation Mono", "DejaVu Sans Mono", monospace;
    font-size: 13px;
}

QWidget#areaPlayer {
    background: transparent;
}

QFrame#cabecalho {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #A3C414, stop:1 #8bac0f);
    border: none;
    border-bottom: 4px solid #000000;
    border-radius: 0px;
}

QFrame#barraControles {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #A3C414, stop:1 #8bac0f);
    border: 4px solid #000000;
}

QLabel#logo {
    color: #000000;
    font-size: 22px;
    font-weight: bold;
    letter-spacing: 3px;
}

QLabel#relogio {
    color: #8bac0f;
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #000000, stop:1 #003300);
    border: 4px solid #000000;
    border-radius: 0px;
    padding: 2px 8px;
    font-family: "Courier New", "Liberation Mono", "DejaVu Sans Mono", monospace;
    font-size: 13px;
    font-weight: bold;
}

QLabel#capa {
    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1,
        stop:0 #003300, stop:1 #000000);
    border: 4px solid #000000;
    border-radius: 0px;
    color: #00FF00;
    font-size: 20px;
    font-weight: bold;
}

QLabel#tituloMusica {
    background: transparent;
    border: none;
    color: #000000;
    font-size: 14px;
    font-weight: bold;
    letter-spacing: 1px;
}

QLabel#artistaMusica {
    background: transparent;
    border: none;
    color: #556B2F;
    font-size: 13px;
    font-weight: bold;
}

QLabel#tempo {
    background: transparent;
    border: none;
    color: #556B2F;
    min-width: 40px;
    font-weight: bold;
}

QLabel#tituloPainel {
    background: transparent;
    border: none;
    color: #000000;
    font-weight: bold;
    letter-spacing: 2px;
}

QLabel#musicaTocando {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #003300, stop:1 #000000);
    color: #00FF00;
    border: 2px solid #000000;
    border-radius: 0px;
    padding: 2px 6px;
    font-weight: bold;
}

QPushButton {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #A3C414, stop:1 #8bac0f);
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

QPushButton#botaoMinimizar, QPushButton#botaoApoio {
    padding: 4px 8px;
}

QPushButton:hover,
QPushButton#botaoControle:hover,
QPushButton#botaoAuxiliar:hover,
QPushButton#botaoMinimizar:hover, QPushButton#botaoApoio:hover {
    background-color: #A3C414;
    color: #000000;
}

QPushButton:pressed,
QPushButton#botaoControle:pressed,
QPushButton#botaoAuxiliar:pressed,
QPushButton#botaoMinimizar:pressed, QPushButton#botaoApoio:pressed {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #003300, stop:1 #000000);
    color: #8bac0f;
}

QPushButton:disabled {
    background-color: #8bac0f;
    color: #556B2F;
    border-color: #556B2F;
}

QTabWidget::pane {
    background: transparent;
    border: none;
}

QTabBar::tab {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #A3C414, stop:1 #8bac0f);
    color: #000000;
    border: 4px solid #000000;
    border-bottom: none;
    padding: 5px 12px;
}

QTabBar::tab:selected {
    background-color: #000000;
    color: #8bac0f;
}

QTabBar::tab:hover:!selected {
    background-color: #A3C414;
    color: #000000;
}

QListWidget {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #000000, stop:1 #003300);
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
    background-color: #003300;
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
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #556B2F, stop:1 #000000);
    border: none;
    width: 16px;
    margin: -6px 0;
    border-radius: 0px;
}

QComboBox {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #A3C414, stop:1 #8bac0f);
    color: #000000;
    border: 4px solid #000000;
    border-radius: 0px;
    padding: 2px 8px;
}

QComboBox QAbstractItemView {
    /* Fundo claro da "tela" LCD: a regra geral de QWidget (texto #000000)
       também vale para os itens da lista, então o texto sai preto. Com fundo
       preto (como era antes) os nomes dos temas ficavam invisíveis. */
    background-color: #8bac0f;
    color: #000000;
    border: 4px solid #000000;
    selection-background-color: #003300;
    selection-color: #00FF00;
    outline: none;
}

/* Itens da lista de temas com cor explícita: a regra geral de QWidget
   vencia o selection-color e o item destacado ficava ilegível. */
QComboBox QAbstractItemView::item {
    color: #000000;
    padding: 3px 6px;
}

QComboBox QAbstractItemView::item:selected,
QComboBox QAbstractItemView::item:selected:!active,
QComboBox QAbstractItemView::item:hover {
    background-color: #003300;
    color: #00FF00;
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
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #000000, stop:1 #556B2F);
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
# Red Blood: terminal de horror, preto quase puro e vermelho sangue vivo.
# ---------------------------------------------------------------------------
TEMA_RedBlood = """
QMainWindow, QWidget {
    color: #ff3333;
    font-family: "Courier New", "DejaVu Sans Mono", monospace;
    font-size: 14px;
}

QWidget#areaPlayer {
    background: transparent;
}

QFrame#cabecalho {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #1a0000, stop:1 #0a0a0a);
    border: none;
    border-bottom: 2px solid #ff0000;
    border-radius: 0px;
}

QFrame#barraControles {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #1a0000, stop:1 #000000);
    border: 2px solid #ff0000;
    border-radius: 2px;
}

QLabel#logo {
    color: #ff0000;
    font-size: 22px;
    font-weight: bold;
    letter-spacing: 3px;
}

QLabel#relogio {
    color: #ff3333;
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #330000, stop:1 #1a0000);
    border: 2px solid #ff0000;
    border-radius: 2px;
    padding: 4px 10px;
    font-family: "Courier New", "DejaVu Sans Mono", monospace;
    font-size: 13px;
    font-weight: bold;
}

QLabel#capa {
    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1,
        stop:0 #1a0000, stop:1 #000000);
    border: 2px solid #ff0000;
    border-radius: 2px;
    color: #8b0000;
    font-size: 20px;
    font-weight: bold;
}

QLabel#tituloMusica {
    background: transparent;
    border: none;
    color: #ff3333;
    font-size: 22px;
    font-weight: bold;
    letter-spacing: 1px;
}

QLabel#artistaMusica {
    background: transparent;
    border: none;
    color: #8b0000;
    font-size: 13px;
    font-weight: bold;
}

QLabel#tempo {
    background: transparent;
    border: none;
    color: #8b0000;
    min-width: 40px;
    font-weight: bold;
}

QLabel#tituloPainel {
    background: transparent;
    border: none;
    color: #ff0000;
    font-weight: bold;
    letter-spacing: 1px;
}

QLabel#musicaTocando {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #ff0000, stop:1 #8b0000);
    color: #000000;
    border: none;
    border-radius: 2px;
    padding: 2px 6px;
    font-weight: bold;
}

QLabel {
    color: #ff3333;
}

QPushButton {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #8b0000, stop:1 #330000);
    color: #ff3333;
    border: 1px solid #ff0000;
    padding: 8px 16px;
    border-radius: 2px;
    font-family: "Courier New", "DejaVu Sans Mono", monospace;
    font-weight: bold;
}

QPushButton#botaoControle {
    padding: 10px 20px;
    font-size: 15px;
}

QPushButton#botaoAuxiliar {
    padding: 7px 12px;
}

QPushButton#botaoMinimizar, QPushButton#botaoApoio {
    padding: 5px 10px;
}

QPushButton:hover,
QPushButton#botaoControle:hover,
QPushButton#botaoAuxiliar:hover,
QPushButton#botaoMinimizar:hover, QPushButton#botaoApoio:hover {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #ff0000, stop:1 #8b0000);
    color: #000000;
}

QPushButton:pressed,
QPushButton#botaoControle:pressed,
QPushButton#botaoAuxiliar:pressed,
QPushButton#botaoMinimizar:pressed, QPushButton#botaoApoio:pressed {
    background-color: #330000;
    color: #ff3333;
}

QPushButton:disabled {
    background-color: #1a0000;
    color: #8b0000;
    border-color: #8b0000;
}

QTabWidget::pane {
    background: transparent;
    border: none;
}

QTabBar::tab {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #330000, stop:1 #1a0000);
    color: #ff3333;
    border: 1px solid #ff0000;
    border-bottom: none;
    padding: 7px 16px;
}

QTabBar::tab:selected {
    background-color: #8b0000;
    color: #ffffff;
}

QTabBar::tab:hover:!selected {
    background-color: #330000;
    color: #ff0000;
}

QListWidget {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #1a0000, stop:1 #000000);
    color: #ff3333;
    border: 2px solid #ff0000;
    border-radius: 2px;
    padding: 4px;
    outline: none;
}

QListWidget::item {
    padding: 7px;
    border: none;
}

QListWidget::item:hover {
    background-color: #330000;
    color: #ff0000;
}

QListWidget::item:selected,
QListWidget::item:selected:!active {
    background-color: #8b0000;
    color: #ffffff;
}

QSlider::groove:horizontal {
    height: 8px;
    background-color: #1a0000;
    border: 1px solid #ff0000;
    border-radius: 2px;
}

QSlider::sub-page:horizontal {
    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
        stop:0 #8b0000, stop:1 #ff0000);
    border-radius: 2px;
}

QSlider::handle:horizontal {
    background-color: #ff0000;
    border: 1px solid #ff3333;
    width: 12px;
    margin: -3px 0;
    border-radius: 2px;
}

QComboBox {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #330000, stop:1 #1a0000);
    color: #ff3333;
    border: 1px solid #ff0000;
    border-radius: 2px;
    padding: 4px 8px;
}

QComboBox QAbstractItemView {
    background-color: #1a0000;
    color: #ff3333;
    border: 1px solid #ff0000;
    selection-background-color: #8b0000;
    selection-color: #ffffff;
    outline: none;
}

QStatusBar {
    background-color: #000000;
    color: #ff3333;
    border-top: 2px solid #ff0000;
}

QStatusBar::item {
    border: none;
}

QScrollBar:vertical {
    background-color: #000000;
    width: 12px;
    margin: 0px;
}

QScrollBar::handle:vertical {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #ff0000, stop:1 #8b0000);
    min-height: 20px;
    border-radius: 2px;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}

QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
    background: none;
}

QToolTip {
    background-color: #1a0000;
    color: #ff3333;
    border: 1px solid #ff0000;
    padding: 4px;
}
"""


# ---------------------------------------------------------------------------
# Y2K: Frutiger Aero / aqua-chrome. Fundo céu azul, vidro translúcido,
# botões-bolha lustrosos, molduras cromadas e detalhes rosa chiclete.
# Usa a fonte display GoodLookingFont (dot-matrix) no logo, título e relógio.
# ---------------------------------------------------------------------------
TEMA_Y2K = """
QMainWindow, QWidget {
    color: #17314D;
    font-family: "Verdana", "Tahoma", "DejaVu Sans", sans-serif;
    font-size: 13px;
}

QWidget#areaPlayer {
    background: transparent;
}

QFrame#cabecalho {
    background-color: rgba(255, 255, 255, 0.55);
    border: none;
    border-bottom: 2px solid #2E8BFF;
    border-radius: 0px;
}

QFrame#barraControles {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #F6FAFF, stop:0.5 #DCE7F0, stop:0.51 #C4D3E0, stop:1 #AFBECC);
    border: 1px solid #FFFFFF;
    border-radius: 14px;
}

QLabel#logo {
    color: #2E8BFF;
    font-family: "GoodLookingFont", "Verdana", sans-serif;
    font-size: 26px;
    font-weight: bold;
    letter-spacing: 2px;
}

QLabel#relogio {
    color: #17314D;
    background-color: rgba(255, 255, 255, 0.72);
    border: 2px solid #2E8BFF;
    border-radius: 12px;
    padding: 4px 12px;
    font-family: "GoodLookingFont", "DejaVu Sans Mono", monospace;
    font-size: 15px;
    font-weight: bold;
}

QLabel#capa {
    background-color: rgba(255, 255, 255, 0.85);
    border: 3px solid #FFFFFF;
    border-radius: 16px;
    color: #2E8BFF;
    font-family: "GoodLookingFont", "Verdana", sans-serif;
    font-size: 20px;
    font-weight: bold;
}

QLabel#tituloMusica {
    background: transparent;
    border: none;
    color: #2E8BFF;
    font-family: "GoodLookingFont", "Verdana", sans-serif;
    font-size: 22px;
    font-weight: bold;
}

QLabel#artistaMusica {
    background: transparent;
    border: none;
    color: #B16CF0;
    font-size: 13px;
    font-weight: bold;
}

QLabel#tempo {
    background: transparent;
    border: none;
    color: #2E8BFF;
    font-weight: bold;
    min-width: 40px;
}

QLabel#tituloPainel {
    background: transparent;
    border: none;
    color: #17314D;
    font-family: "GoodLookingFont", "Verdana", sans-serif;
    font-size: 14px;
    font-weight: bold;
    letter-spacing: 1px;
}

QLabel#musicaTocando {
    background-color: #FF8FD4;
    color: #FFFFFF;
    border: 1px solid #FFFFFF;
    border-radius: 8px;
    padding: 2px 8px;
    font-weight: bold;
}

QPushButton {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #FFFFFF, stop:0.5 #DCEEFF, stop:0.51 #B9DAFF, stop:1 #99C7FF);
    color: #17314D;
    border: 1px solid #FFFFFF;
    border-radius: 16px;
    padding: 8px 16px;
    font-weight: bold;
}

QPushButton#botaoControle {
    padding: 10px 20px;
    border-radius: 20px;
}

QPushButton#botaoAuxiliar {
    padding: 7px 14px;
}

QPushButton#botaoMinimizar, QPushButton#botaoApoio {
    padding: 5px 12px;
}

QPushButton:hover,
QPushButton#botaoControle:hover,
QPushButton#botaoAuxiliar:hover,
QPushButton#botaoMinimizar:hover, QPushButton#botaoApoio:hover {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #FFFFFF, stop:0.5 #F0DEFF, stop:0.51 #DCBFFF, stop:1 #C79BFF);
    border: 1px solid #FFFFFF;
    color: #3A1D5C;
}

QPushButton:pressed,
QPushButton#botaoControle:pressed,
QPushButton#botaoAuxiliar:pressed,
QPushButton#botaoMinimizar:pressed, QPushButton#botaoApoio:pressed {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #99C7FF, stop:0.5 #B9DAFF, stop:1 #FFFFFF);
    border: 1px solid #2E8BFF;
    color: #17314D;
}

QPushButton:disabled {
    background-color: rgba(255, 255, 255, 0.4);
    color: #9FB3C6;
    border: 1px solid rgba(255, 255, 255, 0.6);
}

QTabWidget::pane {
    background: transparent;
    border: none;
}

QTabBar::tab {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #FFFFFF, stop:1 #CFE4FF);
    color: #17314D;
    border: 1px solid #FFFFFF;
    border-bottom: none;
    border-top-left-radius: 12px;
    border-top-right-radius: 12px;
    padding: 8px 18px;
    margin-right: 2px;
    font-weight: bold;
}

QTabBar::tab:selected {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #5EA8FF, stop:1 #2E8BFF);
    color: #FFFFFF;
}

QTabBar::tab:hover:!selected {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #FFFFFF, stop:1 #E7D6FF);
    color: #3A1D5C;
}

QListWidget {
    background-color: rgba(255, 255, 255, 0.78);
    color: #17314D;
    border: 2px solid #FFFFFF;
    border-radius: 12px;
    outline: none;
}

QListWidget::item {
    padding: 7px;
    border: none;
    border-radius: 8px;
}

QListWidget::item:hover {
    background-color: #DCECFF;
    color: #2E8BFF;
}

QListWidget::item:selected,
QListWidget::item:selected:!active {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #5EA8FF, stop:1 #2E8BFF);
    color: #FFFFFF;
}

QSlider::groove:horizontal {
    height: 10px;
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #AFBECC, stop:0.5 #DCE7F0, stop:1 #F6FAFF);
    border: 1px solid #FFFFFF;
    border-radius: 5px;
}

QSlider::sub-page:horizontal {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #7FBEFF, stop:1 #2E8BFF);
    border: 1px solid #FFFFFF;
    border-radius: 5px;
}

QSlider::handle:horizontal {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #FFFFFF, stop:1 #B9DAFF);
    border: 1px solid #2E8BFF;
    width: 16px;
    height: 16px;
    margin: -5px 0;
    border-radius: 9px;
}

QComboBox {
    background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
        stop:0 #FFFFFF, stop:1 #DCEEFF);
    color: #17314D;
    border: 1px solid #2E8BFF;
    border-radius: 10px;
    padding: 4px 10px;
    font-weight: bold;
}

QComboBox QAbstractItemView {
    background-color: #F2F8FF;
    color: #17314D;
    border: 2px solid #2E8BFF;
    border-radius: 8px;
    selection-background-color: #2E8BFF;
    selection-color: #FFFFFF;
    outline: none;
}

/* Itens da lista de temas com cor explícita: a regra geral de QWidget
   vencia o selection-color e o item destacado ficava ilegível. */
QComboBox QAbstractItemView::item {
    color: #17314D;
    padding: 3px 6px;
}

QComboBox QAbstractItemView::item:selected,
QComboBox QAbstractItemView::item:selected:!active,
QComboBox QAbstractItemView::item:hover {
    background-color: #2E8BFF;
    color: #FFFFFF;
}

QStatusBar {
    background-color: rgba(255, 255, 255, 0.55);
    color: #17314D;
    border-top: 2px solid #2E8BFF;
    font-weight: bold;
}

QStatusBar::item {
    border: none;
}

QScrollBar:vertical {
    background: transparent;
    width: 14px;
    margin: 2px;
}

QScrollBar::handle:vertical {
    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0,
        stop:0 #FFFFFF, stop:0.5 #AFD0FF, stop:1 #7FBEFF);
    min-height: 24px;
    border: 1px solid #FFFFFF;
    border-radius: 6px;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}

QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
    background: none;
}

QToolTip {
    background-color: #F2F8FF;
    color: #17314D;
    border: 2px solid #2E8BFF;
    border-radius: 8px;
    padding: 4px;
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
    "Y2K": TEMA_Y2K,
}


def obter_tema(nome: str) -> str:
    """Retorna o CSS do tema pedido ou o tema Bocchi como padrão."""
    return TEMAS.get(nome, TEMA_BOCCHI)
