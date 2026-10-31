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


# ---------------------------------------------------------------------------
# Tema LCD: visor de cristal líquido verde-oliva, carcaça preta e teclas.
# Sem sombras, gradientes ou transparências: apenas cores sólidas.
# ---------------------------------------------------------------------------
TEMA_LCD = """
QMainWindow {
    background-color: #8bac0f;
    color: #000000;
    font-family: "Courier New", "Liberation Mono", "DejaVu Sans Mono", monospace;
    font-size: 13px;
}

QWidget {
    background-color: #8bac0f;
    color: #000000;
    font-family: "Courier New", "Liberation Mono", "DejaVu Sans Mono", monospace;
    font-size: 13px;
}

/* Carcaça do aparelho: borda preta grossa ao redor do player. */
QWidget#areaPlayer {
    background-color: #8bac0f;
    border: 4px solid #000000;
}

QFrame#cabecalho {
    background-color: #8bac0f;
    border: none;
    border-bottom: 4px solid #000000;
    border-radius: 0px;
}

QLabel {
    background-color: #8bac0f;
    color: #000000;
}

QLabel#capa {
    background-color: #8bac0f;
    border: 4px solid #000000;
    border-radius: 0px;
    color: #000000;
    font-size: 22px;
    font-weight: bold;
}

QLabel#tituloMusica {
    background-color: #8bac0f;
    color: #000000;
    font-size: 18px;
    font-weight: bold;
}

QLabel#artistaMusica, QLabel#tempo {
    background-color: #8bac0f;
    color: #000000;
    font-size: 13px;
}

QLabel#tituloPainel, QLabel#rotuloPlaylists {
    background-color: #8bac0f;
    color: #000000;
    font-weight: bold;
}

/* Música atual na Fila: bloco preto com texto verde do visor. */
QLabel#musicaTocando {
    background-color: #000000;
    color: #8bac0f;
    border: none;
    border-radius: 0px;
    padding: 3px 6px;
}

/* Teclas físicas do aparelho. */
QPushButton {
    background-color: #8bac0f;
    color: #000000;
    border: 4px solid #000000;
    border-radius: 0px;
    padding: 5px 10px;
    font-family: "Courier New", "Liberation Mono", "DejaVu Sans Mono", monospace;
    font-weight: bold;
}

QPushButton:hover {
    background-color: #9cbe1a;
    color: #000000;
}

QPushButton:pressed {
    background-color: #78970d;
    color: #000000;
    border: 4px solid #000000;
}

QPushButton:focus {
    outline: none;
}

QListWidget {
    background-color: #8bac0f;
    color: #000000;
    border: 4px solid #000000;
    border-radius: 0px;
    outline: none;
    font-family: "Courier New", "Liberation Mono", "DejaVu Sans Mono", monospace;
    font-size: 13px;
}

QListWidget::item {
    background-color: #8bac0f;
    color: #000000;
    padding: 3px 5px;
    border: none;
}

QListWidget::item:hover {
    background-color: #9cbe1a;
    color: #000000;
}

QListWidget::item:selected,
QListWidget::item:selected:!active,
QListWidget::item:selected:hover {
    background-color: #000000;
    color: #8bac0f;
}

QTabWidget::pane {
    background-color: #8bac0f;
    border: 4px solid #000000;
    border-radius: 0px;
    top: -4px;
}

QTabBar::tab {
    background-color: #8bac0f;
    color: #000000;
    border: 4px solid #000000;
    border-bottom: none;
    border-radius: 0px;
    padding: 4px 12px;
    margin-right: -4px;
    font-weight: bold;
}

QTabBar::tab:selected {
    background-color: #000000;
    color: #8bac0f;
}

QTabBar::tab:hover {
    background-color: #9cbe1a;
    color: #000000;
}

/* Barra de progresso: retângulo preto grosso, sem preenchimento verde. */
QSlider {
    background-color: #8bac0f;
    outline: none;
}

QSlider::groove:horizontal {
    height: 8px;
    background-color: #000000;
    border: 4px solid #000000;
    border-radius: 0px;
}

QSlider::sub-page:horizontal,
QSlider::add-page:horizontal {
    background-color: #000000;
    border-radius: 0px;
}

QSlider::handle:horizontal {
    background-color: #8bac0f;
    border: 3px solid #000000;
    width: 12px;
    margin: -5px 0;
    border-radius: 0px;
}

QSlider::handle:horizontal:hover {
    background-color: #9cbe1a;
}

QComboBox {
    background-color: #8bac0f;
    color: #000000;
    border: 3px solid #000000;
    border-radius: 0px;
    padding: 3px 6px;
    font-weight: bold;
}

QComboBox::drop-down {
    subcontrol-origin: padding;
    subcontrol-position: top right;
    width: 20px;
    background-color: #8bac0f;
    border-left: 3px solid #000000;
}

QComboBox QAbstractItemView {
    background-color: #8bac0f;
    color: #000000;
    border: 3px solid #000000;
    selection-background-color: #000000;
    selection-color: #8bac0f;
    outline: none;
}

QStatusBar {
    background-color: #8bac0f;
    color: #000000;
    border: 4px solid #000000;
    border-top: none;
    padding: 0px 6px;
    font-family: "Courier New", "Liberation Mono", "DejaVu Sans Mono", monospace;
}

QStatusBar::item {
    border: none;
}

QScrollBar:vertical {
    background-color: #8bac0f;
    width: 14px;
    margin: 0px;
    border-left: 2px solid #000000;
}

QScrollBar::handle:vertical {
    background-color: #000000;
    min-height: 20px;
    border-radius: 0px;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
    background-color: #8bac0f;
}

QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
    background-color: #8bac0f;
}

QToolTip {
    background-color: #000000;
    color: #8bac0f;
    border: 2px solid #000000;
}
"""


# Dicionário usado pela interface para trocar de tema pelo nome.
TEMAS = {
    "Matrix": TEMA_MATRIX,
    "Bocchi": TEMA_BOCCHI,
    "LCD": TEMA_LCD,
}


def obter_tema(nome: str) -> str:
    """Retorna o CSS do tema pedido ou o tema Matrix como padrão."""
    return TEMAS.get(nome, TEMA_MATRIX)
