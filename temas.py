"""
Temas visuais da Lily.

Cada tema é uma string de folha de estilo (QSS) aplicada na janela
principal. Para adicionar um tema novo, basta criar outra constante e
registrá-la no dicionário TEMAS.
"""

# ---------------------------------------------------------------------------
# Tema Matrix: verde neon sobre preto, visual "terminal".
# Bordas simples (1px) para evitar o efeito de borda dupla do Qt.
# ---------------------------------------------------------------------------
TEMA_MATRIX = """
QMainWindow, QWidget {
    background-color: #000000;
    color: #00ff41;
    font-family: "DejaVu Sans Mono", "Consolas", monospace;
    font-size: 13px;
}

QFrame#cabecalho {
    background-color: #050505;
    border: none;
    border-bottom: 1px solid #00ff41;
    border-radius: 0px;
}

QLabel#capa {
    background-color: #071007;
    border: 1px solid #00ff41;
    border-radius: 6px;
    color: #00ff41;
    font-size: 18px;
    font-weight: bold;
}

QLabel#tituloPainel {
    background: transparent;
    border: none;
    color: #00ff41;
    font-size: 15px;
    font-weight: bold;
}

QLabel#tituloMusica {
    background: transparent;
    border: none;
    color: #00ff41;
    font-size: 20px;
    font-weight: bold;
}

QLabel#artistaMusica {
    background: transparent;
    border: none;
    color: #00a82b;
    font-size: 13px;
}

QLabel#tempo {
    background: transparent;
    border: none;
    color: #00a82b;
    min-width: 40px;
}

QPushButton {
    background-color: #000000;
    color: #00ff41;
    border: 1px solid #00ff41;
    border-radius: 4px;
    padding: 6px 12px;
}

QPushButton:hover {
    background-color: #00ff41;
    color: #000000;
}

QPushButton:pressed {
    background-color: #00a82b;
    color: #000000;
}

QPushButton:disabled {
    color: #005c17;
    border-color: #005c17;
}

QPushButton#botaoPrincipal {
    font-weight: bold;
    padding: 7px 22px;
}

QTabWidget::pane {
    border: none;
    background-color: #000000;
}

QTabBar::tab {
    background-color: #050505;
    color: #00a82b;
    border: none;
    border-bottom: 1px solid #003b0f;
    padding: 8px 18px;
}

QTabBar::tab:selected {
    color: #00ff41;
    border-bottom: 1px solid #00ff41;
}

QTabBar::tab:hover {
    color: #7dff9e;
}

QListWidget {
    background-color: #050505;
    color: #00ff41;
    border: 1px solid #003b0f;
    border-radius: 4px;
    outline: none;
}

QListWidget::item {
    padding: 6px;
    border: none;
}

QListWidget::item:hover {
    background-color: #072b0d;
}

QListWidget::item:selected {
    background-color: #00ff41;
    color: #000000;
}

/* Destaque da música que está tocando na Fila. */
QLabel#musicaTocando {
    background-color: #003b0f;
    color: #00ff41;
    border: none;
    border-radius: 3px;
    padding: 0px;
    font-weight: bold;
}

QSlider::groove:horizontal {
    height: 4px;
    background-color: #003b0f;
    border: none;
    border-radius: 2px;
}

QSlider::sub-page:horizontal {
    background-color: #00ff41;
    border-radius: 2px;
}

QSlider::handle:horizontal {
    background-color: #00ff41;
    width: 12px;
    margin: -4px 0;
    border: none;
    border-radius: 6px;
}

QComboBox {
    background-color: #000000;
    color: #00ff41;
    border: 1px solid #00ff41;
    border-radius: 4px;
    padding: 4px 8px;
}

QComboBox QAbstractItemView {
    background-color: #050505;
    color: #00ff41;
    border: 1px solid #00ff41;
    selection-background-color: #00ff41;
    selection-color: #000000;
}

QStatusBar {
    background-color: #050505;
    color: #00a82b;
    border-top: 1px solid #003b0f;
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
    background-color: #005c17;
    min-height: 20px;
    border-radius: 5px;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}

QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
    background: none;
}
"""

# ---------------------------------------------------------------------------
# Tema Bocchi: rosa claro sobre roxo/escuro, visual suave.
# ---------------------------------------------------------------------------
TEMA_BOCCHI = """
QMainWindow, QWidget {
    background-color: #1b1118;
    color: #ffe3ef;
    font-family: "DejaVu Sans", "Segoe UI", sans-serif;
    font-size: 13px;
}

QFrame#cabecalho {
    background-color: #241521;
    border: none;
    border-bottom: 1px solid #ff9ecb;
    border-radius: 0px;
}

QLabel#capa {
    background-color: #2e1a27;
    border: 1px solid #ff9ecb;
    border-radius: 8px;
    color: #ff9ecb;
    font-size: 18px;
    font-weight: bold;
}

QLabel#tituloPainel {
    background: transparent;
    border: none;
    color: #ff9ecb;
    font-size: 15px;
    font-weight: bold;
}

QLabel#tituloMusica {
    background: transparent;
    border: none;
    color: #ffe3ef;
    font-size: 20px;
    font-weight: bold;
}

QLabel#artistaMusica {
    background: transparent;
    border: none;
    color: #d48aae;
    font-size: 13px;
}

QLabel#tempo {
    background: transparent;
    border: none;
    color: #d48aae;
    min-width: 40px;
}

QPushButton {
    background-color: #2a1a24;
    color: #ffe3ef;
    border: 1px solid #ff9ecb;
    border-radius: 6px;
    padding: 6px 12px;
}

QPushButton:hover {
    background-color: #ff9ecb;
    color: #1b1118;
}

QPushButton:pressed {
    background-color: #e57cb2;
    color: #1b1118;
}

QPushButton:disabled {
    color: #6d4559;
    border-color: #6d4559;
}

QPushButton#botaoPrincipal {
    font-weight: bold;
    padding: 7px 22px;
    background-color: #ff9ecb;
    color: #1b1118;
}

QPushButton#botaoPrincipal:hover {
    background-color: #ffc0dd;
}

QTabWidget::pane {
    border: none;
    background-color: #1b1118;
}

QTabBar::tab {
    background-color: #241521;
    color: #d48aae;
    border: none;
    border-bottom: 1px solid #4a2b3d;
    padding: 8px 18px;
}

QTabBar::tab:selected {
    color: #ff9ecb;
    border-bottom: 1px solid #ff9ecb;
}

QTabBar::tab:hover {
    color: #ffe3ef;
}

QListWidget {
    background-color: #241521;
    color: #ffe3ef;
    border: 1px solid #4a2b3d;
    border-radius: 6px;
    outline: none;
}

QListWidget::item {
    padding: 6px;
    border: none;
}

QListWidget::item:hover {
    background-color: #35202f;
}

QListWidget::item:selected {
    background-color: #ff9ecb;
    color: #1b1118;
}

/* Destaque da música que está tocando na Fila. */
QLabel#musicaTocando {
    background-color: #5a2342;
    color: #ffd6e7;
    border: none;
    border-radius: 4px;
    padding: 0px;
    font-weight: bold;
}

QSlider::groove:horizontal {
    height: 4px;
    background-color: #4a2b3d;
    border: none;
    border-radius: 2px;
}

QSlider::sub-page:horizontal {
    background-color: #ff9ecb;
    border-radius: 2px;
}

QSlider::handle:horizontal {
    background-color: #ff9ecb;
    width: 12px;
    margin: -4px 0;
    border: none;
    border-radius: 6px;
}

QComboBox {
    background-color: #2a1a24;
    color: #ffe3ef;
    border: 1px solid #ff9ecb;
    border-radius: 6px;
    padding: 4px 8px;
}

QComboBox QAbstractItemView {
    background-color: #241521;
    color: #ffe3ef;
    border: 1px solid #ff9ecb;
    selection-background-color: #ff9ecb;
    selection-color: #1b1118;
}

QStatusBar {
    background-color: #241521;
    color: #d48aae;
    border-top: 1px solid #4a2b3d;
}

QStatusBar::item {
    border: none;
}

QScrollBar:vertical {
    background-color: #1b1118;
    width: 10px;
    margin: 0px;
}

QScrollBar::handle:vertical {
    background-color: #6d4559;
    min-height: 20px;
    border-radius: 5px;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}

QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
    background: none;
}
"""


# Dicionário usado pela interface para trocar de tema pelo nome.
TEMAS = {
    "Matrix": TEMA_MATRIX,
    "Bocchi": TEMA_BOCCHI,
}


def obter_tema(nome: str) -> str:
    """Retorna o CSS do tema pedido ou o tema Matrix como padrão."""
    return TEMAS.get(nome, TEMA_MATRIX)
