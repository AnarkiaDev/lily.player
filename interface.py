"""
Interface gráfica da Lily.

Constrói a janela principal (QMainWindow) com três layouts distintos em um
QStackedWidget:

- Terminal: layout textual, usado pelo tema Matrix.
- Bocchi: layout com capa grande e botões arredondados, usado pelo tema Bocchi.
- LCD: visor verde-oliva com capa central, listas reduzidas e teclas, usado
  pelo tema LCD.

A Biblioteca exibe somente as músicas da playlist selecionada. A Fila
começa vazia e só é preenchida pelo duplo clique em uma música da
Biblioteca: nesse momento todas as músicas da playlist são embaralhadas,
a música clicada vai para o topo e a reprodução começa. O botão
"Embaralhar" reordena apenas a Fila, preservando a música atual no topo.

A lógica de reprodução fica em player_vlc.py e a de configuração em
config_manager.py; aqui apenas conectamos as duas coisas à interface.
"""

from pathlib import Path

from PyQt6.QtCore import QDateTime, QEvent, Qt, QTimer, pyqtSignal
from PyQt6.QtWidgets import (
    QComboBox,
    QFileDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QListWidget,
    QListWidgetItem,
    QMainWindow,
    QPushButton,
    QSlider,
    QStackedWidget,
    QStatusBar,
    QTabWidget,
    QVBoxLayout,
    QWidget,
)

from config_manager import ConfigManager
from logica_shuffle import embaralhar_lista
from player_vlc import PlayerVLC
from temas import TEMAS, obter_tema

# Extensões que a biblioteca considera como música.
EXTENSOES_AUDIO = {
    ".mp3",
    ".flac",
    ".ogg",
    ".oga",
    ".wav",
    ".m4a",
    ".aac",
    ".opus",
    ".wma",
}


class BarraStatus(QStatusBar):
    """Barra de status que acompanha a caixa alta do visor LCD."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self._caixa_alta = False
        self._mensagem = ""

    def showMessage(self, mensagem: str, timeout: int = 0) -> None:
        self._mensagem = str(mensagem)
        texto = self._mensagem.upper() if self._caixa_alta else self._mensagem
        super().showMessage(texto, timeout)

    def definir_caixa_alta(self, ativo: bool) -> None:
        if self._caixa_alta == ativo:
            return
        self._caixa_alta = ativo
        texto = self._mensagem.upper() if ativo else self._mensagem
        super().showMessage(texto)


class MiniPlayer(QWidget):
    """Janela compacta e flutuante com capa, título e controles.

    O clique no fundo (ou na capa/título) restaura a janela principal. Os
    botões internos continuam funcionando normalmente, pois aceitam o
    clique antes que ele chegue ao MiniPlayer.
    """

    clicado = pyqtSignal()

    CSS_TEMAS = {
        "Matrix": """
        QFrame#miniContainer {
            background-color: #050505;
            border: 2px solid #00ff41;
            border-radius: 18px;
        }
        QLabel#miniCapa {
            background-color: #071007;
            border: 1px solid #00ff41;
            border-radius: 0px;
            color: #00ff41;
            font-size: 17px;
            font-weight: bold;
        }
        QLabel#miniTitulo {
            background-color: transparent;
            color: #00ff41;
            font-family: "DejaVu Sans Mono", "Consolas", monospace;
            font-size: 14px;
            font-weight: bold;
        }
        QPushButton {
            background-color: #000000;
            color: #00ff41;
            border: 1px solid #00ff41;
            border-radius: 6px;
            padding: 0px;
            font-family: "DejaVu Sans Mono", "Consolas", monospace;
            font-size: 14px;
            font-weight: bold;
        }
        QPushButton:hover {
            background-color: #00ff41;
            color: #000000;
        }
        QPushButton:pressed {
            background-color: #00a82b;
            color: #000000;
        }
        """,
        "Bocchi": """
        QFrame#miniContainer {
            background-color: #241521;
            border: 2px solid #ff9ecb;
            border-radius: 18px;
        }
        QLabel#miniCapa {
            background-color: #2e1a27;
            border: 1px solid #ff9ecb;
            border-radius: 0px;
            color: #ff9ecb;
            font-size: 17px;
            font-weight: bold;
        }
        QLabel#miniTitulo {
            background-color: transparent;
            color: #ffe3ef;
            font-family: "DejaVu Sans", "Segoe UI", sans-serif;
            font-size: 14px;
            font-weight: bold;
        }
        QPushButton {
            background-color: #2a1a24;
            color: #ffe3ef;
            border: 1px solid #ff9ecb;
            border-radius: 8px;
            padding: 0px;
            font-family: "DejaVu Sans", "Segoe UI", sans-serif;
            font-size: 14px;
            font-weight: bold;
        }
        QPushButton:hover {
            background-color: #ff9ecb;
            color: #1b1118;
        }
        QPushButton:pressed {
            background-color: #e57cb2;
            color: #1b1118;
        }
        """,
        "LCD": """
        QFrame#miniContainer {
            background-color: #8bac0f;
            border: 4px solid #000000;
            border-radius: 18px;
        }
        QLabel#miniCapa {
            background-color: #8bac0f;
            border: 4px solid #000000;
            border-radius: 0px;
            color: #000000;
            font-size: 17px;
            font-weight: bold;
        }
        QLabel#miniTitulo {
            background-color: transparent;
            color: #000000;
            font-family: "Courier New", "Liberation Mono", "DejaVu Sans Mono", monospace;
            font-size: 14px;
            font-weight: bold;
        }
        QPushButton {
            background-color: #8bac0f;
            color: #000000;
            border: 4px solid #000000;
            border-radius: 0px;
            padding: 0px;
            font-family: "Courier New", "Liberation Mono", "DejaVu Sans Mono", monospace;
            font-size: 14px;
            font-weight: bold;
        }
        QPushButton:hover {
            background-color: #9cbe1a;
            color: #000000;
        }
        QPushButton:pressed {
            background-color: #78970d;
            color: #000000;
        }
        """,
    }

    def __init__(self):
        super().__init__()

        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.WindowStaysOnTopHint
            | Qt.WindowType.Tool
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.setFixedSize(380, 120)
        self.setWindowTitle("Lily MiniPlayer")
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setToolTip("Clique no fundo para restaurar a janela principal")

        self._tema_atual = "Matrix"
        self._titulo_completo = "Nenhuma música"
        self._arrastando = False
        self._arrastou = False
        self._posicao_global = None
        self._posicao_janela = None

        self._container = QFrame()
        self._container.setObjectName("miniContainer")
        layout = QHBoxLayout(self._container)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setSpacing(12)

        self.capa = QLabel("LILY")
        self.capa.setObjectName("miniCapa")
        self.capa.setFixedSize(84, 84)
        self.capa.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.capa.setAttribute(
            Qt.WidgetAttribute.WA_TransparentForMouseEvents, True
        )
        layout.addWidget(self.capa)

        direita = QVBoxLayout()
        direita.setSpacing(6)

        self.titulo = QLabel(self._titulo_completo)
        self.titulo.setObjectName("miniTitulo")
        self.titulo.setToolTip(self._titulo_completo)
        self.titulo.setFixedWidth(240)
        self.titulo.setAttribute(
            Qt.WidgetAttribute.WA_TransparentForMouseEvents, True
        )
        direita.addWidget(self.titulo)
        direita.addStretch()

        controles = QHBoxLayout()
        controles.setSpacing(8)

        self.botao_anterior = QPushButton("◀◀")
        self.botao_play = QPushButton("▶")
        self.botao_proxima = QPushButton("▶▶")

        for botao, dica in (
            (self.botao_anterior, "Música anterior"),
            (self.botao_play, "Tocar/Pausar"),
            (self.botao_proxima, "Próxima música"),
        ):
            botao.setToolTip(dica)
            botao.setCursor(Qt.CursorShape.PointingHandCursor)
            botao.setFixedSize(48, 30)
            controles.addWidget(botao)

        controles.addStretch()
        direita.addLayout(controles)
        layout.addLayout(direita, 1)

        raiz = QVBoxLayout(self)
        raiz.setContentsMargins(0, 0, 0, 0)
        raiz.addWidget(self._container)

        self.aplicar_tema("Matrix")
        self._atualizar_titulo()

    def aplicar_tema(self, nome: str) -> None:
        """Aplica ao MiniPlayer as cores e a tipografia do tema atual."""
        if nome not in self.CSS_TEMAS:
            nome = "Matrix"
        self._tema_atual = nome
        self.setStyleSheet(self.CSS_TEMAS[nome])
        self._atualizar_titulo()

    def definir_musica(self, titulo: str, capa=None) -> None:
        """Atualiza a capa e o título exibidos no MiniPlayer."""
        self._titulo_completo = titulo or "Nenhuma música"
        self._atualizar_titulo()

        if capa is not None and not capa.isNull():
            self.capa.clear()
            self.capa.setPixmap(
                capa.scaled(
                    self.capa.size(),
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation,
                )
            )
        else:
            self.capa.clear()
            self.capa.setText("LILY")

    def definir_tocando(self, tocando: bool) -> None:
        """Sincroniza o símbolo e a dica do botão Play/Pause."""
        self.botao_play.setText("⏸" if tocando else "▶")
        self.botao_play.setToolTip("Pausar" if tocando else "Tocar")

    def _atualizar_titulo(self) -> None:
        texto = self._titulo_completo
        if self._tema_atual == "LCD":
            texto = texto.upper()

        largura = max(0, self.titulo.width() - 4)
        texto = self.titulo.fontMetrics().elidedText(
            texto,
            Qt.TextElideMode.ElideRight,
            largura,
        )
        self.titulo.setText(texto)
        self.titulo.setToolTip(self._titulo_completo)

    def showEvent(self, event) -> None:
        super().showEvent(event)
        self._atualizar_titulo()

    def mousePressEvent(self, event) -> None:
        if event.button() == Qt.MouseButton.LeftButton:
            self._arrastando = True
            self._arrastou = False
            self._posicao_global = event.globalPosition().toPoint()
            self._posicao_janela = self.pos()
            event.accept()
            return
        super().mousePressEvent(event)

    def mouseMoveEvent(self, event) -> None:
        if (
            self._arrastando
            and self._posicao_global is not None
            and self._posicao_janela is not None
            and event.buttons() & Qt.MouseButton.LeftButton
        ):
            delta = event.globalPosition().toPoint() - self._posicao_global
            if delta.manhattanLength() > 3:
                self._arrastou = True
            self.move(self._posicao_janela + delta)
            event.accept()
            return
        super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event) -> None:
        if (
            event.button() == Qt.MouseButton.LeftButton
            and self._arrastando
        ):
            self._arrastando = False
            arrastou = self._arrastou
            self._arrastou = False
            self._posicao_global = None
            self._posicao_janela = None
            event.accept()

            # Um clique curto restaura a janela principal; um arrasto move
            # o MiniPlayer sem fechá-lo.
            if not arrastou:
                self.clicado.emit()
            return
        super().mouseReleaseEvent(event)


class JanelaPrincipal(QMainWindow):
    """Janela principal da Lily com três layouts alternáveis."""

    # ------------------------------------------------------------------
    # Estilos específicos de cada tela.
    # O CSS global vem de temas.py; aqui ficam apenas ajustes de layout.
    # ------------------------------------------------------------------
    CSS_TERMINAL = """
    QListWidget {
        background: transparent;
        border: none;
        font-family: "DejaVu Sans Mono", "Consolas", monospace;
    }
    QListWidget::item {
        padding: 1px 2px;
        border: none;
    }
    QTabWidget::pane {
        border: none;
    }
    QTabBar::tab {
        background: transparent;
        border: none;
        padding: 4px 8px;
    }
    QTabBar::tab:selected {
        background: transparent;
        border: none;
        font-weight: bold;
    }
    QPushButton#botaoComando {
        background: transparent;
        border: none;
        padding: 4px 6px;
        font-family: "DejaVu Sans Mono", "Consolas", monospace;
    }
    QPushButton#botaoComando:hover, QPushButton#botaoComando:pressed {
        background: transparent;
        border: none;
        color: #ffffff;
    }
    QSlider::groove:horizontal {
        height: 2px;
        border-radius: 0;
    }
    QSlider::sub-page:horizontal {
        border-radius: 0;
    }
    QSlider::handle:horizontal {
        width: 8px;
        border-radius: 0;
        margin: -3px 0;
    }
    QLabel#tituloMusica {
        font-size: 16px;
    }
    QLabel#rotuloPlaylists {
        font-weight: bold;
    }
    """

    CSS_BOCCHI = """
    QPushButton#botaoBocchi {
        border-radius: 18px;
        padding: 10px 18px;
        font-size: 14px;
    }
    QListWidget {
        border-radius: 10px;
    }
    QLabel#tituloMusica {
        font-size: 22px;
        font-weight: bold;
    }
    QLabel#artistaMusica {
        font-size: 13px;
    }
    """

    # Relógio retrô da barra superior. O CSS é anexado ao tema atual para
    # que a cor e a tipografia acompanhem Matrix, Bocchi ou LCD.
    CSS_RELOGIO = {
        "Matrix": """
        QLabel#relogio {
            color: #00ff41;
            background-color: #050505;
            border: 1px solid #003b0f;
            border-radius: 3px;
            padding: 3px 8px;
            font-family: "DejaVu Sans Mono", "Consolas", monospace;
            font-size: 13px;
            font-weight: bold;
            letter-spacing: 1px;
        }
        """,
        "Bocchi": """
        QLabel#relogio {
            color: #ff9ecb;
            background-color: #241521;
            border: 1px solid #ff9ecb;
            border-radius: 6px;
            padding: 3px 8px;
            font-family: "DejaVu Sans", "Segoe UI", sans-serif;
            font-size: 13px;
            font-weight: bold;
        }
        """,
        "LCD": """
        QLabel#relogio {
            color: #000000;
            background-color: #8bac0f;
            border: 3px solid #000000;
            border-radius: 0px;
            padding: 3px 8px;
            font-family: "Courier New", "Liberation Mono", "DejaVu Sans Mono", monospace;
            font-size: 13px;
            font-weight: bold;
            letter-spacing: 1px;
        }
        """,
    }

    # ------------------------------------------------------------------
    # Inicialização
    # ------------------------------------------------------------------
    def __init__(self):
        super().__init__()

        # Estado da aplicação.
        self.config = ConfigManager()
        self.player = PlayerVLC(self)

        # A Biblioteca é uma vitrine: guarda apenas as músicas da playlist
        # selecionada no painel esquerdo. A Fila é a lista de ação e começa
        # vazia; ela só é preenchida pelo duplo clique na Biblioteca.
        self.playlist_selecionada: str | None = None
        self.arquivos_biblioteca: list[str] = []
        self.fila: list[str] = []
        self.indice_fila = -1

        # Cada tela tem seu próprio conjunto de widgets. O estado (fila,
        # biblioteca, configurações e player) é único e compartilhado.
        self.telas: dict[str, dict] = {}
        self.nome_tela_atual = "Terminal"
        self.tema_atual = self.config.tema
        self.aba_atual = "biblioteca"

        # Atualiza barra de progresso e tempos a cada meio segundo.
        self._timer = QTimer(self)
        self._timer.setInterval(500)
        self._timer.timeout.connect(self._atualizar_progresso)

        # Atualiza o relógio da barra superior a cada segundo.
        self._relogio_timer = QTimer(self)
        self._relogio_timer.setInterval(1000)
        self._relogio_timer.timeout.connect(self._atualizar_relogio)

        self._montar_interface()
        self._atualizar_relogio()
        self._relogio_timer.start()
        self._conectar_sinais()

        # O MiniPlayer é uma janela independente, sem parent, para poder
        # continuar visível enquanto a janela principal está oculta.
        self.miniplayer = MiniPlayer()
        self.miniplayer.botao_anterior.clicked.connect(self._musica_anterior)
        self.miniplayer.botao_play.clicked.connect(self._alternar_reproducao)
        self.miniplayer.botao_proxima.clicked.connect(self._proxima_musica)
        self.miniplayer.clicado.connect(self._restaurar_janela_principal)

        self.aplicar_tema(self.config.tema)
        self._restaurar_estado()

    @property
    def tela_atual(self) -> dict:
        """Conjunto de widgets da tela visível no momento."""
        return self.telas[self.nome_tela_atual]

    # ------------------------------------------------------------------
    # Montagem da interface
    # ------------------------------------------------------------------
    def _montar_interface(self) -> None:
        self.setWindowTitle("Lily")
        self.resize(1050, 760)
        self.setMinimumSize(860, 620)
        self.setStatusBar(BarraStatus(self))

        central = QWidget()
        central.setObjectName("areaPlayer")
        self.setCentralWidget(central)

        raiz = QVBoxLayout(central)
        raiz.setContentsMargins(12, 12, 12, 12)
        raiz.setSpacing(10)

        # A barra superior (relógio, volume e tema) é compartilhada pelas
        # três telas.
        raiz.addWidget(self._criar_barra_superior())

        # O restante da janela muda de layout conforme o tema.
        self.stack = QStackedWidget()
        self.stack.addWidget(self._criar_tela_terminal())
        self.stack.addWidget(self._criar_tela_bocchi())
        self.stack.addWidget(self._criar_tela_lcd())
        raiz.addWidget(self.stack, 1)

        self.statusBar().showMessage("Pronto.")

    def _criar_barra_superior(self) -> QFrame:
        """Barra fixa com relógio, volume e seletor de tema."""
        barra = QFrame()
        barra.setObjectName("cabecalho")

        layout = QHBoxLayout(barra)
        layout.setContentsMargins(14, 10, 14, 10)
        layout.setSpacing(10)

        logo = QLabel("LILY")
        fonte = logo.font()
        fonte.setPointSize(18)
        fonte.setBold(True)
        logo.setFont(fonte)
        layout.addWidget(logo)
        layout.addSpacing(16)

        self.relogio = QLabel()
        self.relogio.setObjectName("relogio")
        self.relogio.setAlignment(Qt.AlignmentFlag.AlignVCenter)
        self.relogio.setToolTip("Data e hora atuais")
        layout.addWidget(self.relogio)
        layout.addStretch()

        rotulo_volume = QLabel("VOL")
        self.barra_volume = QSlider(Qt.Orientation.Horizontal)
        self.barra_volume.setRange(0, 100)
        self.barra_volume.setFixedWidth(130)

        rotulo_tema = QLabel("TEMA")
        self.combo_tema = QComboBox()
        self.combo_tema.addItems(list(TEMAS.keys()))
        self.combo_tema.setFixedWidth(120)

        self.botao_minimizar = QPushButton("MINIMIZAR")
        self.botao_minimizar.setToolTip(
            "Ocultar a janela principal e abrir o MiniPlayer"
        )
        self.botao_minimizar.setCursor(Qt.CursorShape.PointingHandCursor)

        layout.addWidget(rotulo_volume)
        layout.addWidget(self.barra_volume)
        layout.addSpacing(12)
        layout.addWidget(rotulo_tema)
        layout.addWidget(self.combo_tema)
        layout.addSpacing(4)
        layout.addWidget(self.botao_minimizar)
        return barra

    def _atualizar_relogio(self) -> None:
        """Atualiza o relógio no formato retrô [ SÁB, 31/10 - 15:30:00 ]."""
        dias_semana = ("SEG", "TER", "QUA", "QUI", "SEX", "SÁB", "DOM")
        agora = QDateTime.currentDateTime()
        dia_semana = dias_semana[agora.date().dayOfWeek() - 1]
        data_hora = agora.toString("dd/MM - HH:mm:ss")
        self.relogio.setText(f"[ {dia_semana}, {data_hora} ]")

    # ------------------------------------------------------------------
    # Componentes comuns às três telas
    # ------------------------------------------------------------------
    def _criar_componentes_tela(self, nome: str) -> dict:
        """Cria os widgets de uma tela, sem posicioná-los no layout."""
        tela: dict = {"nome": nome}

        tela["capa"] = QLabel("LILY")
        tela["capa"].setObjectName("capa")
        tela["capa"].setAlignment(Qt.AlignmentFlag.AlignCenter)

        tela["titulo_musica"] = QLabel("Nenhuma música")
        tela["titulo_musica"].setObjectName("tituloMusica")
        tela["titulo_musica"].setWordWrap(True)

        tela["artista_musica"] = QLabel("Adicione uma pasta para começar")
        tela["artista_musica"].setObjectName("artistaMusica")
        tela["artista_musica"].setWordWrap(True)

        tela["lista_playlists"] = QListWidget()
        tela["lista_playlists"].setToolTip(
            "Clique em uma pasta para carregar as músicas na Biblioteca."
        )
        tela["botao_adicionar_pasta"] = QPushButton(
            self._texto_auxiliar(nome, "adicionar_pasta")
        )
        self._configurar_botao_auxiliar(tela["botao_adicionar_pasta"], nome)

        tela["abas"] = QTabWidget()
        tela["aba_biblioteca"] = self._criar_aba_biblioteca(tela, nome)
        tela["aba_fila"] = self._criar_aba_fila(tela, nome)
        tela["abas"].addTab(
            tela["aba_biblioteca"], self._texto_aba(nome, "biblioteca")
        )
        tela["abas"].addTab(tela["aba_fila"], self._texto_aba(nome, "fila"))

        tela["barra_progresso"] = QSlider(Qt.Orientation.Horizontal)
        tela["barra_progresso"].setRange(0, 1000)
        if nome == "LCD":
            # Espaço para o retângulo preto grosso do visor.
            tela["barra_progresso"].setFixedHeight(24)

        tela["tempo_atual"] = QLabel("0:00")
        tela["tempo_atual"].setObjectName("tempo")
        tela["tempo_total"] = QLabel("0:00")
        tela["tempo_total"].setObjectName("tempo")
        tela["tempo_total"].setAlignment(
            Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter
        )

        textos = {
            "Terminal": {
                "anterior": "[ PREV ]",
                "play": "[ PLAY ]",
                "parar": "[ STOP ]",
                "proxima": "[ NEXT ]",
                "embaralhar": "[ SHUFFLE ]",
            },
            "Bocchi": {
                "anterior": "Anterior",
                "play": "Tocar",
                "parar": "Parar",
                "proxima": "Próxima",
                "embaralhar": "Embaralhar",
            },
            "LCD": {
                "anterior": "◀◀",
                "play": "▶",
                "parar": "■",
                "proxima": "▶▶",
                "embaralhar": "⇄",
            },
        }

        for chave, texto in textos[nome].items():
            botao = QPushButton(texto)
            if chave == "play":
                fonte = botao.font()
                fonte.setBold(True)
                botao.setFont(fonte)

            if nome == "Terminal":
                botao.setObjectName("botaoComando")
            elif nome == "Bocchi":
                botao.setObjectName("botaoBocchi")
                botao.setMinimumHeight(46)
                botao.setMinimumWidth(90)
            else:
                botao.setObjectName("botaoLCD")
                botao.setFixedHeight(38)
                botao.setMinimumWidth(48)

            botao.setCursor(Qt.CursorShape.PointingHandCursor)
            tela[f"botao_{chave}"] = botao

        return tela

    @staticmethod
    def _texto_auxiliar(nome: str, tipo: str) -> str:
        """Textos dos botões auxiliares variam conforme o layout."""
        textos = {
            "Terminal": {
                "adicionar_pasta": "[ ADD FOLDER ]",
                "limpar_fila": "[ CLEAR ]",
            },
            "Bocchi": {
                "adicionar_pasta": "Adicionar pasta",
                "limpar_fila": "Limpar fila",
            },
            "LCD": {
                "adicionar_pasta": "+ PASTA",
                "limpar_fila": "LIMPAR",
            },
        }
        return textos[nome][tipo]

    @staticmethod
    def _configurar_botao_auxiliar(botao: QPushButton, nome: str) -> None:
        """Aplica o estilo de botão auxiliar adequado à tela."""
        if nome == "Terminal":
            botao.setObjectName("botaoComando")
        elif nome == "Bocchi":
            botao.setObjectName("botaoBocchi")
            botao.setMinimumHeight(38)
        else:
            botao.setObjectName("botaoLCD")
        botao.setCursor(Qt.CursorShape.PointingHandCursor)

    @staticmethod
    def _texto_aba(nome: str, tipo: str) -> str:
        if nome == "Terminal":
            return "BIBLIOTECA" if tipo == "biblioteca" else "FILA"
        if nome == "LCD":
            return "BIB" if tipo == "biblioteca" else "FILA"
        return "Biblioteca" if tipo == "biblioteca" else "Fila"

    @staticmethod
    def _texto_visor(tela: dict, texto: str) -> str:
        """No LCD, todo texto do visor aparece em caixa alta."""
        return texto.upper() if tela.get("nome") == "LCD" else texto

    def _criar_aba_biblioteca(self, tela: dict, nome: str) -> QWidget:
        """Aba somente de consulta com todas as músicas encontradas."""
        pagina = QWidget()
        layout = QVBoxLayout(pagina)
        layout.setContentsMargins(8, 8, 8, 8)
        layout.setSpacing(6)

        barra = QHBoxLayout()
        tela["rotulo_biblioteca"] = QLabel("Selecione uma playlist")
        tela["rotulo_biblioteca"].setObjectName("artistaMusica")
        tela["rotulo_biblioteca"].setToolTip(
            "A Biblioteca mostra apenas as músicas da playlist selecionada."
        )

        barra.addWidget(tela["rotulo_biblioteca"])
        barra.addStretch()

        tela["lista_biblioteca"] = QListWidget()
        tela["lista_biblioteca"].setToolTip(
            "Duplo clique toca a playlist inteira embaralhada, "
            "começando por esta música."
        )

        layout.addLayout(barra)
        layout.addWidget(tela["lista_biblioteca"], 1)
        return pagina

    def _criar_aba_fila(self, tela: dict, nome: str) -> QWidget:
        """Aba com a Fila de reprodução, preenchida pelo duplo clique."""
        pagina = QWidget()
        layout = QVBoxLayout(pagina)
        layout.setContentsMargins(8, 8, 8, 8)
        layout.setSpacing(6)

        barra = QHBoxLayout()
        tela["rotulo_fila"] = QLabel("A fila está vazia")
        tela["rotulo_fila"].setObjectName("artistaMusica")

        tela["botao_limpar_fila"] = QPushButton(
            self._texto_auxiliar(nome, "limpar_fila")
        )
        self._configurar_botao_auxiliar(tela["botao_limpar_fila"], nome)

        barra.addWidget(tela["rotulo_fila"])
        barra.addStretch()
        barra.addWidget(tela["botao_limpar_fila"])

        tela["lista_fila"] = QListWidget()
        tela["lista_fila"].setToolTip(
            "Clique duas vezes em uma música da Fila para tocar."
        )

        layout.addLayout(barra)
        layout.addWidget(tela["lista_fila"], 1)
        return pagina

    @staticmethod
    def _criar_linha_progresso(tela: dict) -> QHBoxLayout:
        linha = QHBoxLayout()
        linha.setSpacing(8)
        linha.addWidget(tela["tempo_atual"])
        linha.addWidget(tela["barra_progresso"], 1)
        linha.addWidget(tela["tempo_total"])
        return linha

    def _criar_linha_botoes(self, tela: dict, nome: str) -> QHBoxLayout:
        linha = QHBoxLayout()
        linha.setSpacing(12 if nome == "Bocchi" else 6)

        # Terminal alinha os comandos à esquerda; Bocchi e LCD centralizam.
        if nome != "Terminal":
            linha.addStretch()

        for chave in ("anterior", "play", "parar", "proxima", "embaralhar"):
            linha.addWidget(tela[f"botao_{chave}"])

        linha.addStretch()
        return linha

    # ------------------------------------------------------------------
    # Telas
    # ------------------------------------------------------------------
    def _criar_tela_terminal(self) -> QWidget:
        """Layout textual e compacto para o tema Matrix."""
        tela = self._criar_componentes_tela("Terminal")
        pagina = QWidget()

        raiz = QHBoxLayout(pagina)
        raiz.setContentsMargins(10, 10, 10, 10)
        raiz.setSpacing(14)

        lateral = QWidget()
        lateral.setFixedWidth(240)
        lat = QVBoxLayout(lateral)
        lat.setContentsMargins(0, 0, 0, 0)
        lat.setSpacing(6)

        # Capa minúscula à esquerda, como um selo do terminal.
        tela["capa"].setFixedSize(56, 56)
        lat.addWidget(tela["capa"], 0, Qt.AlignmentFlag.AlignLeft)
        lat.addWidget(tela["titulo_musica"])
        lat.addWidget(tela["artista_musica"])
        lat.addSpacing(10)

        rotulo = QLabel("> PLAYLISTS")
        rotulo.setObjectName("rotuloPlaylists")
        lat.addWidget(rotulo)
        lat.addWidget(tela["lista_playlists"], 1)
        lat.addWidget(tela["botao_adicionar_pasta"])
        raiz.addWidget(lateral)

        direita = QVBoxLayout()
        direita.setSpacing(8)
        direita.addWidget(tela["abas"], 1)
        direita.addLayout(self._criar_linha_progresso(tela))
        direita.addLayout(self._criar_linha_botoes(tela, "Terminal"))
        raiz.addLayout(direita, 1)

        pagina.setStyleSheet(self.CSS_TERMINAL)
        tela["pagina"] = pagina
        self.telas["Terminal"] = tela
        return pagina

    def _criar_tela_bocchi(self) -> QWidget:
        """Layout com capa grande e botões arredondados para o tema Bocchi."""
        tela = self._criar_componentes_tela("Bocchi")
        pagina = QWidget()

        raiz = QHBoxLayout(pagina)
        raiz.setContentsMargins(10, 10, 10, 10)
        raiz.setSpacing(16)

        lateral = QWidget()
        lateral.setFixedWidth(210)
        lat = QVBoxLayout(lateral)
        lat.setContentsMargins(0, 0, 0, 0)
        lat.setSpacing(8)

        rotulo = QLabel("Playlists")
        rotulo.setObjectName("tituloPainel")
        lat.addWidget(rotulo)
        lat.addWidget(tela["lista_playlists"], 1)
        lat.addWidget(tela["botao_adicionar_pasta"])
        raiz.addWidget(lateral)

        direita = QVBoxLayout()
        direita.setSpacing(8)

        # Capa grande e centralizada no topo.
        tela["capa"].setFixedSize(230, 230)
        direita.addWidget(tela["capa"], 0, Qt.AlignmentFlag.AlignHCenter)
        tela["titulo_musica"].setAlignment(Qt.AlignmentFlag.AlignCenter)
        tela["artista_musica"].setAlignment(Qt.AlignmentFlag.AlignCenter)
        direita.addWidget(tela["titulo_musica"])
        direita.addWidget(tela["artista_musica"])
        direita.addSpacing(6)

        direita.addWidget(tela["abas"], 1)
        direita.addLayout(self._criar_linha_progresso(tela))
        direita.addLayout(self._criar_linha_botoes(tela, "Bocchi"))
        raiz.addLayout(direita, 1)

        pagina.setStyleSheet(self.CSS_BOCCHI)
        tela["pagina"] = pagina
        self.telas["Bocchi"] = tela
        return pagina

    def _criar_tela_lcd(self) -> QWidget:
        """Visor LCD: listas compactas, capa central e teclas físicas."""
        tela = self._criar_componentes_tela("LCD")
        pagina = QWidget()

        raiz = QVBoxLayout(pagina)
        raiz.setContentsMargins(10, 10, 10, 10)
        raiz.setSpacing(8)

        # O topo fica com altura fixa para a lista de músicas não empurrar
        # a capa e os botões para fora da tela.
        topo_widget = QWidget()
        topo_widget.setFixedHeight(180)
        topo = QHBoxLayout(topo_widget)
        topo.setContentsMargins(0, 0, 0, 0)
        topo.setSpacing(12)

        lateral = QWidget()
        lateral.setFixedWidth(200)
        lat = QVBoxLayout(lateral)
        lat.setContentsMargins(0, 0, 0, 0)
        lat.setSpacing(4)

        rotulo = QLabel("PLAYLISTS")
        rotulo.setObjectName("tituloPainel")
        lat.addWidget(rotulo)
        tela["lista_playlists"].setFixedHeight(120)
        lat.addWidget(tela["lista_playlists"])
        lat.addWidget(tela["botao_adicionar_pasta"])
        topo.addWidget(lateral)

        direita_topo = QVBoxLayout()
        direita_topo.setSpacing(4)
        # Poucos itens visíveis por vez, como em um visor de LCD.
        tela["abas"].setFixedHeight(150)
        tela["lista_biblioteca"].setFixedHeight(100)
        tela["lista_fila"].setFixedHeight(100)
        direita_topo.addWidget(tela["abas"])
        topo.addLayout(direita_topo, 1)
        raiz.addWidget(topo_widget, 0)
        raiz.addStretch(1)

        # Capa central com borda quadrada (definida em TEMA_LCD).
        tela["capa"].setFixedSize(190, 190)
        raiz.addWidget(tela["capa"], 0, Qt.AlignmentFlag.AlignHCenter)
        tela["titulo_musica"].setAlignment(Qt.AlignmentFlag.AlignCenter)
        tela["artista_musica"].setAlignment(Qt.AlignmentFlag.AlignCenter)
        raiz.addWidget(tela["titulo_musica"])
        raiz.addWidget(tela["artista_musica"])
        raiz.addLayout(self._criar_linha_progresso(tela))
        raiz.addLayout(self._criar_linha_botoes(tela, "LCD"))

        tela["pagina"] = pagina
        self.telas["LCD"] = tela
        return pagina

    # ------------------------------------------------------------------
    # Sinais
    # ------------------------------------------------------------------
    def _conectar_sinais(self) -> None:
        # Conecta os widgets das três telas aos mesmos handlers. O handler
        # sempre age sobre a tela visível e sobre o estado global.
        for tela in self.telas.values():
            tela["botao_anterior"].clicked.connect(self._musica_anterior)
            tela["botao_play"].clicked.connect(self._alternar_reproducao)
            tela["botao_parar"].clicked.connect(self._parar)
            tela["botao_proxima"].clicked.connect(self._proxima_musica)
            tela["botao_embaralhar"].clicked.connect(self._embaralhar)

            tela["botao_adicionar_pasta"].clicked.connect(self._adicionar_pasta)
            tela["botao_limpar_fila"].clicked.connect(self._limpar_fila)

            tela["lista_playlists"].itemClicked.connect(
                self._selecionar_playlist
            )
            tela["lista_biblioteca"].itemDoubleClicked.connect(
                self._tocar_playlist_embaralhada
            )
            tela["lista_fila"].itemDoubleClicked.connect(self._tocar_item_fila)

            tela["barra_progresso"].sliderReleased.connect(self._buscar_posicao)
            tela["abas"].currentChanged.connect(self._registrar_aba_atual)

        self.barra_volume.valueChanged.connect(self._mudar_volume)
        self.barra_volume.sliderReleased.connect(self.config.salvar)
        self.combo_tema.currentTextChanged.connect(self._mudar_tema)
        self.botao_minimizar.clicked.connect(self._abrir_miniplayer)

        self.player.estado_alterado.connect(self._sincronizar_botao_play)
        self.player.fim_musica.connect(self._ao_fim_musica)

    def _registrar_aba_atual(self, indice: int) -> None:
        """Guarda a aba ativa para repeti-la ao trocar de layout."""
        if self.sender() is self.tela_atual["abas"]:
            self.aba_atual = "fila" if indice == 1 else "biblioteca"

    # ------------------------------------------------------------------
    # Tema e troca de tela
    # ------------------------------------------------------------------
    def aplicar_tema(self, nome: str | None = None) -> None:
        """Aplica o CSS e troca a tela visível do QStackedWidget.

        Matrix -> Terminal, Bocchi -> Bocchi e LCD -> LCD.
        """
        nome = nome or self.tema_atual

        if nome not in TEMAS:
            nome = "Matrix"
        css = obter_tema(nome)

        # O CSS do relógio é anexado ao tema para manter a cor e a
        # tipografia coerentes com Matrix, Bocchi ou LCD.
        self.setStyleSheet(css + self.CSS_RELOGIO.get(nome, ""))
        self.tema_atual = nome
        self.config.tema = nome

        if hasattr(self, "miniplayer"):
            self.miniplayer.aplicar_tema(nome)

        barra_status = self.statusBar()
        if isinstance(barra_status, BarraStatus):
            barra_status.definir_caixa_alta(nome == "LCD")

        if hasattr(self, "combo_tema"):
            self.combo_tema.blockSignals(True)
            self.combo_tema.setCurrentText(nome)
            self.combo_tema.blockSignals(False)

        tela_nome = {
            "Matrix": "Terminal",
            "Bocchi": "Bocchi",
            "LCD": "LCD",
        }.get(nome, "Terminal")

        self.nome_tela_atual = tela_nome
        if hasattr(self, "stack"):
            self.stack.setCurrentWidget(self.telas[tela_nome]["pagina"])
            # A tela que estava escondida pode estar desatualizada; recria
            # suas listas a partir do estado global antes de exibi-la.
            self._sincronizar_tela(tela_nome)

    def _mudar_tema(self, nome: str) -> None:
        self.aplicar_tema(nome)
        self.config.salvar()
        self.statusBar().showMessage(f"Tema {nome} aplicado.")

    # ------------------------------------------------------------------
    # Playlists (pastas salvas)
    # ------------------------------------------------------------------
    def _atualizar_playlists(self) -> None:
        """Atualiza o painel de playlists da tela visível."""
        self._atualizar_playlists_tela(self.tela_atual)

    def _atualizar_playlists_tela(self, tela: dict) -> None:
        lista = tela["lista_playlists"]
        lista.clear()

        for pasta in self.config.pastas_musicas:
            caminho = Path(pasta)
            nome = caminho.name or str(caminho)
            item = QListWidgetItem(self._texto_visor(tela, nome))
            item.setData(Qt.ItemDataRole.UserRole, pasta)
            item.setToolTip(pasta)
            lista.addItem(item)

        self._selecionar_playlist_na_lista(tela, self.playlist_selecionada)

    def _selecionar_playlist_na_lista(
        self,
        tela: dict,
        pasta: str | None,
    ) -> None:
        """Marca visualmente a playlist selecionada no painel esquerdo."""
        lista = tela["lista_playlists"]

        if not pasta:
            lista.clearSelection()
            return

        for linha in range(lista.count()):
            item = lista.item(linha)
            if item.data(Qt.ItemDataRole.UserRole) == pasta:
                lista.setCurrentItem(item)
                return

        lista.clearSelection()

    def _selecionar_playlist(self, item: QListWidgetItem) -> None:
        """Clique no painel esquerdo: carrega a playlist na Biblioteca."""
        pasta = item.data(Qt.ItemDataRole.UserRole)
        if not pasta:
            return

        self._carregar_playlist(pasta)

    def _carregar_playlist(self, pasta: str | Path) -> None:
        """Atualiza a Biblioteca com as músicas da playlist escolhida.

        A Fila não é alterada: ela só recebe músicas pelo duplo clique na
        Biblioteca. Ao trocar de playlist, a Biblioteca é limpa e recriada
        somente com as músicas da nova pasta.
        """
        caminho = str(pasta)
        musicas = self._buscar_musicas_na_pasta(caminho)

        self.playlist_selecionada = caminho
        self.arquivos_biblioteca = musicas

        for tela in self.telas.values():
            self._selecionar_playlist_na_lista(tela, caminho)
            self._preencher_lista_biblioteca(tela, musicas)
            self._atualizar_rotulo_biblioteca(tela)

        nome = Path(caminho).name or caminho
        if musicas:
            self.statusBar().showMessage(
                f"Playlist '{nome}' carregada na Biblioteca "
                f"({len(musicas)} música(s))."
            )
        else:
            self.statusBar().showMessage(
                f"A playlist '{nome}' não contém músicas."
            )

    # ------------------------------------------------------------------
    # Biblioteca (somente exibição)
    # ------------------------------------------------------------------
    @staticmethod
    def _buscar_musicas_na_pasta(pasta: str | Path) -> list[str]:
        """Retorna todas as músicas encontradas dentro de uma pasta."""
        caminho_pasta = Path(pasta)
        if not caminho_pasta.is_dir():
            return []

        return [
            str(arquivo)
            for arquivo in sorted(caminho_pasta.rglob("*"))
            if arquivo.suffix.lower() in EXTENSOES_AUDIO
        ]

    def _limpar_biblioteca(self) -> None:
        """Esvazia a Biblioteca quando nenhuma playlist está selecionada."""
        self.playlist_selecionada = None
        self.arquivos_biblioteca = []

        for tela in self.telas.values():
            self._selecionar_playlist_na_lista(tela, None)
            self._preencher_lista_biblioteca(tela, [])
            self._atualizar_rotulo_biblioteca(tela)

    def _preencher_lista_biblioteca(self, tela: dict, caminhos: list[str]) -> None:
        """Recria a lista da Biblioteca de uma tela a partir dos caminhos."""
        tela["lista_biblioteca"].clear()

        for caminho in caminhos:
            item = QListWidgetItem(
                self._texto_visor(tela, Path(caminho).stem)
            )
            item.setData(Qt.ItemDataRole.UserRole, caminho)
            item.setToolTip(caminho)
            tela["lista_biblioteca"].addItem(item)

    def _atualizar_rotulo_biblioteca(self, tela: dict) -> None:
        total = tela["lista_biblioteca"].count()

        if not self.playlist_selecionada:
            texto = "Selecione uma playlist no painel esquerdo"
        else:
            nome = (
                Path(self.playlist_selecionada).name
                or self.playlist_selecionada
            )
            if total == 0:
                texto = f"'{nome}' não contém músicas"
            else:
                texto = f"{total} música(s) em '{nome}'"

        tela["rotulo_biblioteca"].setText(self._texto_visor(tela, texto))

    def _adicionar_pasta(self) -> None:
        pasta = QFileDialog.getExistingDirectory(
            self,
            "Escolher pasta de músicas",
            str(Path.home()),
        )
        if not pasta:
            return

        if self.config.adicionar_pasta(pasta):
            self._atualizar_playlists()
            self._carregar_playlist(pasta)
        else:
            self.statusBar().showMessage("Essa pasta já está nas playlists.")

    def _tocar_playlist_embaralhada(self, item: QListWidgetItem) -> None:
        """Duplo clique na Biblioteca: toca a playlist atual embaralhada.

        A música clicada é forçada para a posição 0 da Fila; as demais
        músicas da playlist são embaralhadas. A Biblioteca não é alterada.
        """
        caminho = item.data(Qt.ItemDataRole.UserRole)
        if not caminho:
            return

        if not self.playlist_selecionada:
            self.statusBar().showMessage(
                "Selecione uma playlist no painel esquerdo primeiro."
            )
            return

        musicas = list(self.arquivos_biblioteca)
        if caminho not in musicas:
            self.statusBar().showMessage(
                "Essa música não pertence à playlist selecionada."
            )
            return

        self.fila = embaralhar_lista(musicas, caminho)
        self.indice_fila = 0
        self._atualizar_lista_fila()

        tela = self.tela_atual
        tela["abas"].setCurrentWidget(tela["aba_fila"])
        self._tocar_arquivo(caminho)

    # ------------------------------------------------------------------
    # Reprodução
    # ------------------------------------------------------------------
    def _tocar_arquivo(self, caminho: str) -> None:
        if not self.player.disponivel:
            self.statusBar().showMessage(
                "python-vlc não encontrado: reprodução indisponível."
            )
            return

        if not self.player.carregar(caminho):
            self.statusBar().showMessage("Não foi possível abrir essa música.")
            return

        self.player.tocar()
        self._atualizar_info_tela(self.tela_atual, caminho)
        self._sincronizar_indice_fila()
        self.destacar_musica_atual()

        self.config.ultima_musica = caminho
        self.config.salvar()

        self._timer.start()
        self.statusBar().showMessage(f"Tocando: {Path(caminho).stem}")

    def _atualizar_info_tela(self, tela: dict, caminho: str) -> None:
        """Atualiza título, artista e capa de uma tela específica."""
        arquivo = Path(caminho)
        tela["titulo_musica"].setText(
            self._texto_visor(tela, arquivo.stem)
        )
        tela["artista_musica"].setText(
            self._texto_visor(tela, arquivo.parent.name)
        )

        tela["capa"].clear()
        capa = self.player.extrair_capa(caminho)
        if capa is not None and not capa.isNull():
            tela["capa"].setPixmap(
                capa.scaled(
                    tela["capa"].size(),
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation,
                )
            )
        else:
            tela["capa"].setText("LILY")

        if hasattr(self, "miniplayer"):
            self.miniplayer.definir_musica(arquivo.stem, capa)

    def _alternar_reproducao(self) -> None:
        if not self.player.disponivel:
            self.statusBar().showMessage(
                "python-vlc não encontrado: reprodução indisponível."
            )
            return

        if self.player.esta_tocando():
            self.player.pausar()
            return

        if not self.fila:
            self.statusBar().showMessage(
                "A Fila está vazia. Dê duplo clique em uma música da Biblioteca."
            )
            return

        # A Fila é a única fonte de reprodução. Só retoma se a música atual
        # realmente pertence a ela; caso contrário, começa pela primeira.
        atual = self.player.arquivo_atual
        if self.indice_fila >= 0 and atual in self.fila:
            self.player.retomar()
            self._timer.start()
        else:
            self._tocar_arquivo(self.fila[0])

    def _parar(self) -> None:
        self.player.parar()
        self._timer.stop()

        # Todas as telas compartilham o mesmo estado; zera as três barras.
        for tela in self.telas.values():
            tela["barra_progresso"].setValue(0)
            tela["tempo_atual"].setText("0:00")
            tela["tempo_total"].setText("0:00")

        self.statusBar().showMessage("Reprodução parada.")

    def _proxima_musica(self) -> None:
        if not self.fila:
            self.statusBar().showMessage(
                "A Fila está vazia. Dê duplo clique em uma música da Biblioteca."
            )
            return

        if self.indice_fila < 0:
            proximo = 0
        else:
            proximo = (self.indice_fila + 1) % len(self.fila)

        self._tocar_arquivo(self.fila[proximo])

    def _musica_anterior(self) -> None:
        if not self.fila:
            self.statusBar().showMessage(
                "A Fila está vazia. Dê duplo clique em uma música da Biblioteca."
            )
            return

        if self.indice_fila <= 0:
            anterior = len(self.fila) - 1
        else:
            anterior = self.indice_fila - 1

        self._tocar_arquivo(self.fila[anterior])

    def _ao_fim_musica(self) -> None:
        """Avança automaticamente pela Fila; se for a única música, para."""
        if len(self.fila) > 1:
            self._proxima_musica()
        else:
            self._parar()

    def _texto_botao_play(self, nome_tela: str, tocando: bool) -> str:
        if nome_tela == "Terminal":
            return "[ PAUSE ]" if tocando else "[ PLAY ]"
        if nome_tela == "LCD":
            return "⏸" if tocando else "▶"
        return "Pausar" if tocando else "Tocar"

    def _sincronizar_botao_play(self, tocando: bool) -> None:
        """Mantém o texto do botão play coerente em todas as telas."""
        for nome, tela in self.telas.items():
            tela["botao_play"].setText(self._texto_botao_play(nome, tocando))

        if hasattr(self, "miniplayer"):
            self.miniplayer.definir_tocando(tocando)

    def _mudar_volume(self, valor: int) -> None:
        self.player.definir_volume(valor)
        self.config.volume = valor

    def _buscar_posicao(self) -> None:
        tela = self.tela_atual
        if self.player.duracao() > 0:
            self.player.definir_posicao(tela["barra_progresso"].value() / 1000.0)
            self._atualizar_progresso()

    def _atualizar_progresso(self) -> None:
        if not self.player.disponivel or not self.player.arquivo_atual:
            return

        duracao = self.player.duracao()
        posicao = self.player.posicao()
        if duracao <= 0:
            return

        valor = int(posicao / duracao * 1000)
        tempo_atual = self._formatar_tempo(posicao)
        tempo_total = self._formatar_tempo(duracao)

        for tela in self.telas.values():
            barra = tela["barra_progresso"]
            if not barra.isSliderDown():
                barra.setValue(valor)
            tela["tempo_atual"].setText(tempo_atual)
            tela["tempo_total"].setText(tempo_total)

    @staticmethod
    def _formatar_tempo(milissegundos: int) -> str:
        """Converte milissegundos para o formato m:ss ou h:mm:ss."""
        total_segundos = max(0, int(milissegundos // 1000))
        horas, resto = divmod(total_segundos, 3600)
        minutos, segundos = divmod(resto, 60)

        if horas:
            return f"{horas}:{minutos:02d}:{segundos:02d}"
        return f"{minutos}:{segundos:02d}"

    # ------------------------------------------------------------------
    # Embaralhar e Fila
    # ------------------------------------------------------------------
    def _embaralhar(self) -> None:
        """Embaralha SOMENTE a Fila, mantendo a música atual no topo.

        A Biblioteca e o painel de Playlists não são alterados. Se a música
        atual pertence à Fila, ela é preservada na posição 0. Se não
        pertence, a Fila é apenas reordenada: nenhuma música é adicionada.
        """
        if not self.fila:
            self.statusBar().showMessage(
                "A Fila está vazia. Dê duplo clique em uma música da Biblioteca."
            )
            return

        atual = self.player.arquivo_atual
        if atual not in self.fila:
            atual = None

        self.fila = embaralhar_lista(self.fila, atual)
        self._atualizar_lista_fila()

        tela = self.tela_atual
        tela["abas"].setCurrentWidget(tela["aba_fila"])
        self.statusBar().showMessage(
            "Fila embaralhada. Música atual mantida no topo."
            if atual
            else "Fila embaralhada."
        )

    def _atualizar_lista_fila(self) -> None:
        """Recria a lista visual da Fila da tela visível."""
        tela = self.tela_atual
        self._preencher_lista_fila(tela)
        self._sincronizar_indice_fila()
        self.destacar_musica_atual()

    def _preencher_lista_fila(self, tela: dict) -> None:
        """Recria o QListWidget da Fila a partir de self.fila."""
        tela["lista_fila"].clear()

        for caminho in self.fila:
            item = QListWidgetItem(
                self._texto_visor(tela, Path(caminho).stem)
            )
            item.setData(Qt.ItemDataRole.UserRole, caminho)
            item.setToolTip(caminho)
            tela["lista_fila"].addItem(item)

        self._atualizar_rotulo_fila(tela)

    def _atualizar_rotulo_fila(self, tela: dict) -> None:
        if tela["lista_fila"].count():
            texto = f"{tela['lista_fila'].count()} música(s) na Fila"
        else:
            texto = "A Fila está vazia"
        tela["rotulo_fila"].setText(self._texto_visor(tela, texto))

    def _sincronizar_indice_fila(self) -> None:
        """Descobre a posição da música atual dentro da Fila."""
        atual = self.player.arquivo_atual
        if atual and atual in self.fila:
            self.indice_fila = self.fila.index(atual)
        else:
            self.indice_fila = -1

    def _sincronizar_tela(self, nome_tela: str) -> None:
        """Atualiza uma tela inteira a partir do estado global."""
        tela = self.telas[nome_tela]

        self._preencher_lista_biblioteca(tela, self.arquivos_biblioteca)
        self._atualizar_rotulo_biblioteca(tela)
        self._atualizar_playlists_tela(tela)
        self._preencher_lista_fila(tela)

        # Repete a aba que estava aberta (Biblioteca ou Fila) na nova tela.
        tela["abas"].blockSignals(True)
        tela["abas"].setCurrentIndex(1 if self.aba_atual == "fila" else 0)
        tela["abas"].blockSignals(False)

        self._sincronizar_indice_fila()
        self._destacar_musica_atual_tela(tela)
        self._sincronizar_botao_play(self.player.esta_tocando())
        self._atualizar_progresso()

        atual = self.player.arquivo_atual
        if atual and Path(atual).is_file():
            self._atualizar_info_tela(tela, atual)
        else:
            tela["capa"].clear()
            tela["capa"].setText("LILY")
            tela["titulo_musica"].setText(
                self._texto_visor(tela, "Nenhuma música")
            )
            tela["artista_musica"].setText(
                self._texto_visor(tela, "Adicione uma pasta para começar")
            )

    def destacar_musica_atual(self) -> None:
        """Aplica o destaque à música atual na Fila da tela visível."""
        self._destacar_musica_atual_tela(self.tela_atual)

    def _destacar_musica_atual_tela(self, tela: dict) -> None:
        """Versão do destaque que recebe explicitamente uma tela."""
        lista = tela["lista_fila"]

        # Remove o destaque anterior; no máximo um item fica destacado.
        for linha in range(lista.count()):
            item = lista.item(linha)
            if lista.itemWidget(item) is not None:
                lista.removeItemWidget(item)

        if not (0 <= self.indice_fila < lista.count()):
            return

        item = lista.item(self.indice_fila)
        rotulo = QLabel(item.text())
        rotulo.setObjectName("musicaTocando")
        # Deixa os cliques passarem para o QListWidget (duplo clique para tocar).
        rotulo.setAttribute(
            Qt.WidgetAttribute.WA_TransparentForMouseEvents, True
        )

        lista.setItemWidget(item, rotulo)
        lista.scrollToItem(item)

    def _tocar_item_fila(self, item: QListWidgetItem) -> None:
        caminho = item.data(Qt.ItemDataRole.UserRole)
        if not caminho:
            return

        linha = self.tela_atual["lista_fila"].row(item)
        self._tocar_arquivo(caminho)

        # Em caso de músicas repetidas na Fila, respeita a linha clicada.
        if linha >= 0:
            self.indice_fila = linha
            self.destacar_musica_atual()

    def _limpar_fila(self) -> None:
        self.fila.clear()
        self.indice_fila = -1
        self._atualizar_lista_fila()
        self.statusBar().showMessage("Fila limpa.")

    # ------------------------------------------------------------------
    # MiniPlayer e minimização
    # ------------------------------------------------------------------
    def _posicionar_miniplayer(self) -> None:
        """Coloca o MiniPlayer no canto inferior direito da janela."""
        tela = self.screen()
        if tela is None:
            return

        area = tela.availableGeometry()
        geometria = self.frameGeometry()
        margem = 12

        x = min(
            geometria.right() - self.miniplayer.width(),
            area.right() - self.miniplayer.width() - margem,
        )
        y = min(
            geometria.bottom() - self.miniplayer.height(),
            area.bottom() - self.miniplayer.height() - margem,
        )
        x = max(area.left() + margem, x)
        y = max(area.top() + margem, y)
        self.miniplayer.move(x, y)

    def _abrir_miniplayer(self) -> None:
        """Oculta a janela principal e mostra o MiniPlayer flutuante."""
        if not hasattr(self, "miniplayer"):
            return
        if self.miniplayer.isVisible():
            return

        self._posicionar_miniplayer()
        self._sincronizar_botao_play(self.player.esta_tocando())
        self.miniplayer.show()
        self.miniplayer.raise_()
        self.hide()

    def _restaurar_janela_principal(self) -> None:
        """Fecha o MiniPlayer e restaura a janela principal."""
        if hasattr(self, "miniplayer"):
            self.miniplayer.hide()

        self.showNormal()
        self.raise_()
        self.activateWindow()

    def changeEvent(self, event) -> None:
        """Redireciona a minimização nativa para o MiniPlayer."""
        if (
            event.type() == QEvent.Type.WindowStateChange
            and self.isMinimized()
        ):
            QTimer.singleShot(0, self._abrir_miniplayer)
        super().changeEvent(event)

    # ------------------------------------------------------------------
    # Estado inicial e fechamento
    # ------------------------------------------------------------------
    def _restaurar_estado(self) -> None:
        """Restaura volume, tema, playlists, biblioteca e última música."""
        self.barra_volume.blockSignals(True)
        self.barra_volume.setValue(self.config.volume)
        self.barra_volume.blockSignals(False)
        self.player.definir_volume(self.config.volume)

        self.combo_tema.blockSignals(True)
        self.combo_tema.setCurrentText(self.config.tema)
        self.combo_tema.blockSignals(False)

        self._atualizar_playlists()

        # A Fila sempre começa vazia. A Biblioteca inicia na primeira
        # playlist disponível, mas isso não carrega nada na Fila.
        if self.config.pastas_musicas:
            self._carregar_playlist(self.config.pastas_musicas[0])
        else:
            self._limpar_biblioteca()

        ultima = self.config.ultima_musica
        if ultima and Path(ultima).is_file() and self.player.carregar(ultima):
            self._atualizar_info_tela(self.tela_atual, ultima)
            self.statusBar().showMessage(
                "Última música carregada. Dê duplo clique na Biblioteca "
                "para montar a Fila e tocar."
            )

        if not self.player.disponivel:
            self.statusBar().showMessage(
                "python-vlc não encontrado: a reprodução está desativada."
            )

    def closeEvent(self, event) -> None:
        """Salva as preferências e encerra o VLC ao fechar a janela."""
        if hasattr(self, "miniplayer"):
            self.miniplayer.close()
        self.config.salvar()
        self.player.parar()
        super().closeEvent(event)
