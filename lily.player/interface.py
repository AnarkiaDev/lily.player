"""
Interface gráfica da Lily.

Constrói a janela principal (QMainWindow) com sete layouts distintos em um
QStackedWidget:

- Bocchi: capa centralizada no topo e listas abaixo, com visual pastel.
- Oyasumi Punpun: capa à esquerda, lista à direita e bastante espaço vazio.
- Hotline Miami: capa/título gigantes no topo, lista dominante e controles
  neon embaixo.
- DDLC: capa centralizada, botões quadrados e seleção vermelha.
- Neon Synth: terminal com controles no topo e lista ocupando a largura.
- Matrix: terminal compacto com playlists à esquerda e listas à direita.
- LCD: visor de Game Boy com listas no topo e capa central.

A Biblioteca exibe somente as músicas da playlist selecionada. A Fila
começa vazia e só é preenchida pelo duplo clique em uma música da
Biblioteca: nesse momento todas as músicas da playlist são embaralhadas,
a música clicada vai para o topo e a reprodução começa. O botão
"Embaralhar" reordena apenas a Fila, preservando a música atual no topo.

A lógica de reprodução fica em player_vlc.py e a de configuração em
config_manager.py; aqui apenas conectamos as duas coisas à interface.
"""

import math
import random
from pathlib import Path

from PyQt6.QtCore import QDateTime, QEvent, QPointF, QRectF, Qt, QTimer, pyqtSignal
from PyQt6.QtGui import (
    QColor,
    QLinearGradient,
    QPainter,
    QPen,
    QPixmap,
    QPolygonF,
    QRadialGradient,
)
from PyQt6.QtWidgets import (
    QComboBox,
    QStyledItemDelegate,
    QFileDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QListWidget,
    QListWidgetItem,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QSlider,
    QStackedWidget,
    QStatusBar,
    QTabWidget,
    QVBoxLayout,
    QWidget,
)

from apoio import abrir_apoio, hora_de_lembrar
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


def _capa_quadrada(pixmap, lado: int):
    """Preenche um quadrado de `lado` px com a capa e recorta o centro.

    Assim a arte ocupa todo o espaço, sem distorcer e sem bandas
    transparentes quando a imagem original não é quadrada.
    """
    escalado = pixmap.scaled(
        lado,
        lado,
        Qt.AspectRatioMode.KeepAspectRatioByExpanding,
        Qt.TransformationMode.SmoothTransformation,
    )
    x = max(0, (escalado.width() - lado) // 2)
    y = max(0, (escalado.height() - lado) // 2)
    return escalado.copy(x, y, lado, lado)


# ---------------------------------------------------------------------------
# Fundo temático animado.
#
# Cada tema tem uma cor base + um motivo decorativo pintado atrás da
# interface, usando SOMENTE a paleta daquele tema. A arte estática é assada
# uma única vez num QPixmap (cache); a cada quadro só a animação leve é
# redesenhada por cima — por isso o custo de CPU é baixo.
#
# base, motivo, [cores de destaque]  (todas da paleta original do tema)
# ---------------------------------------------------------------------------
FUNDOS = {
    "Bocchi": ("#2B1B24", "estrelas", ["#FFB6C1", "#D89AAF", "#8E4F68"]),
    "Oyasumi Punpun": ("#000000", "vazio", ["#333333", "#EEEEAA", "#A0B0A0"]),
    "Hotline Miami": ("#1A0B2E", "grid", ["#FF00FF", "#00FFFF", "#240F3D"]),
    "DDLC": ("#FFC0CB", "coracoes", ["#FF6961", "#FFFFFF", "#4B0082"]),
    "Neon Synth": ("#0A0A14", "sintetizador", ["#00FFFF", "#E0B0FF", "#1A1A2E"]),
    "Matrix": ("#000000", "chuva", ["#00FF00", "#008800", "#003B00"]),
    "LCD": ("#8bac0f", "matriz", ["#000000", "#556B2F", "#003300"]),
    "Red Blood": ("#0a0a0a", "brasas", ["#ff0000", "#8b0000", "#330000"]),
    "Y2K": ("#AEE2FF", "bolhas", ["#FFFFFF", "#2E8BFF", "#B16CF0"]),
}


class FundoTematico(QWidget):
    """Área central que se pinta sozinha: cor base da paleta + motivo
    decorativo com animação leve. Os widgets de conteúdo ficam por cima com
    fundo transparente, então a arte aparece nos espaços vazios.
    """

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("areaPlayer")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, False)
        self._tema = "Bocchi"
        self._base = QColor("#2B1B24")
        self._motivo = "estrelas"
        self._cores = [QColor("#FFB6C1"), QColor("#D89AAF"), QColor("#8E4F68")]
        self._t = 0
        self._cache: QPixmap | None = None
        self._part: list[tuple] = []
        self._gerar_particulas()
        self._timer = QTimer(self)
        self._timer.setInterval(55)  # ~18 fps: movimento suave e barato
        self._timer.timeout.connect(self._tick)

    # -- ciclo de vida: só anima enquanto visível --
    def showEvent(self, e) -> None:
        super().showEvent(e)
        if not self._timer.isActive():
            self._timer.start()

    def hideEvent(self, e) -> None:
        super().hideEvent(e)
        self._timer.stop()

    def _tick(self) -> None:
        self._t += 1
        self.update()

    def definir_tema(self, nome: str) -> None:
        base, motivo, cores = FUNDOS.get(nome, FUNDOS["Bocchi"])
        self._tema = nome
        self._base = QColor(base)
        self._motivo = motivo
        self._cores = [QColor(c) for c in cores]
        self._gerar_particulas()
        self._cache = None
        self.update()

    def _gerar_particulas(self) -> None:
        # Poucas partículas, posições pseudo-aleatórias fixas (determinístico,
        # sem alocar nada por quadro).
        r = random.Random(42)
        n = 3 if self._motivo == "vazio" else 26
        self._part = [
            (r.random(), r.random(), 0.3 + r.random(), r.random(),
             r.random() * 6.283)
            for _ in range(n)
        ]

    # -- pintura --
    def paintEvent(self, _) -> None:
        w, h = self.width(), self.height()
        if w <= 0 or h <= 0:
            return
        if self._cache is None or self._cache.size() != self.size():
            self._construir_cache(w, h)
        p = QPainter(self)
        p.drawPixmap(0, 0, self._cache)
        anim = getattr(self, f"_anim_{self._motivo}", None)
        if anim:
            p.setRenderHint(QPainter.RenderHint.Antialiasing, True)
            anim(p, w, h)
        p.end()

    def _construir_cache(self, w: int, h: int) -> None:
        pm = QPixmap(w, h)
        q = QPainter(pm)
        if self._tema == "Y2K":
            g = QLinearGradient(0, 0, 0, h)
            g.setColorAt(0, QColor("#AEE2FF"))
            g.setColorAt(0.5, QColor("#CDEBFF"))
            g.setColorAt(1, QColor("#E6F5FF"))
            q.fillRect(0, 0, w, h, g)
        else:
            q.fillRect(0, 0, w, h, self._base)
        q.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        estatico = getattr(self, f"_static_{self._motivo}", None)
        if estatico:
            estatico(q, w, h)
        q.end()
        self._cache = pm

    # ------------------------------------------------------------------
    # Formas auxiliares
    # ------------------------------------------------------------------
    @staticmethod
    def _cor(base: QColor, alpha: int) -> QColor:
        c = QColor(base)
        c.setAlpha(alpha)
        return c

    def _coracao(self, p, cx, cy, s, cor) -> None:
        p.setBrush(cor)
        p.setPen(Qt.PenStyle.NoPen)
        r = s * 0.5
        p.drawEllipse(QPointF(cx - r * 0.5, cy - r * 0.3), r * 0.6, r * 0.6)
        p.drawEllipse(QPointF(cx + r * 0.5, cy - r * 0.3), r * 0.6, r * 0.6)
        tri = QPolygonF([
            QPointF(cx - r * 0.98, cy - r * 0.02),
            QPointF(cx + r * 0.98, cy - r * 0.02),
            QPointF(cx, cy + r * 1.05),
        ])
        p.drawPolygon(tri)

    def _estrela(self, p, cx, cy, s, cor) -> None:
        p.setBrush(cor)
        p.setPen(Qt.PenStyle.NoPen)
        poly = QPolygonF([
            QPointF(cx, cy - s), QPointF(cx + s * 0.26, cy - s * 0.26),
            QPointF(cx + s, cy), QPointF(cx + s * 0.26, cy + s * 0.26),
            QPointF(cx, cy + s), QPointF(cx - s * 0.26, cy + s * 0.26),
            QPointF(cx - s, cy), QPointF(cx - s * 0.26, cy - s * 0.26),
        ])
        p.drawPolygon(poly)

    # ------------------------------------------------------------------
    # Motivos — parte ESTÁTICA (assada no cache)
    # ------------------------------------------------------------------
    def _static_grid(self, q, w, h) -> None:
        mag, cya = self._cores[0], self._cores[1]
        hy = h * 0.52
        r = min(w, h) * 0.20
        cx = w * 0.5
        # sol com degradê ciano->magenta, recortado no horizonte
        q.save()
        q.setClipRect(QRectF(0, 0, w, hy))
        g = QLinearGradient(0, hy - r, 0, hy + r)
        g.setColorAt(0, QColor(cya))
        g.setColorAt(1, QColor(mag))
        q.setPen(Qt.PenStyle.NoPen)
        q.setBrush(g)
        q.drawEllipse(QPointF(cx, hy), r, r)
        # "persianas" do sol (faixas na cor base)
        for k in range(4):
            yy = hy - r * 0.15 + k * (r * 0.17)
            q.fillRect(int(cx - r), int(yy), int(2 * r),
                       max(2, int(r * 0.05)), self._base)
        q.restore()
        # linhas verticais convergindo ao ponto de fuga
        pen = QPen(self._cor(mag, 90))
        pen.setWidth(1)
        q.setPen(pen)
        vp = QPointF(cx, hy)
        for i in range(-7, 8):
            x = cx + i * (w * 0.5 / 7)
            q.drawLine(QPointF(x, h), vp)
        # linha do horizonte
        pen.setColor(self._cor(cya, 160))
        q.setPen(pen)
        q.drawLine(QPointF(0, hy), QPointF(w, hy))

    def _static_sintetizador(self, q, w, h) -> None:
        lav = self._cores[1]
        pen = QPen(self._cor(lav, 34))
        pen.setWidth(1)
        q.setPen(pen)
        gs = 48
        x = 0
        while x < w:
            q.drawLine(x, 0, x, h)
            x += gs
        y = 0
        while y < h:
            q.drawLine(0, y, w, y)
            y += gs

    def _static_matriz(self, q, w, h) -> None:
        # Pontos de LCD (assados uma vez — custo zero por quadro).
        dark = self._cores[0]
        q.setPen(Qt.PenStyle.NoPen)
        q.setBrush(self._cor(dark, 30))
        gs = 11
        y = 0
        while y < h:
            x = 0
            while x < w:
                q.drawEllipse(x, y, 2, 2)
                x += gs
            y += gs

    def _static_estrelas(self, q, w, h) -> None:
        # Poá fofo bem sutil ao fundo.
        rosa = self._cores[1]
        q.setPen(Qt.PenStyle.NoPen)
        q.setBrush(self._cor(rosa, 24))
        gs = 46
        row = 0
        y = 10
        while y < h:
            x = 10 + (gs // 2 if row % 2 else 0)
            while x < w:
                q.drawEllipse(x, y, 4, 4)
                x += gs
            y += gs
            row += 1

    def _static_coracoes(self, q, w, h) -> None:
        # Marca d'água de corações.
        indigo = self._cores[2]
        gs = 92
        row = 0
        y = 30
        while y < h:
            x = 40 + (gs // 2 if row % 2 else 0)
            while x < w:
                self._coracao(q, x, y, 20, self._cor(indigo, 18))
                x += gs
            y += gs
            row += 1

    def _static_brasas(self, q, w, h) -> None:
        # Brilho vermelho subindo do rodapé (vinheta quente).
        vermelho = self._cores[0]
        g = QRadialGradient(w * 0.5, h * 1.05, w * 0.7)
        g.setColorAt(0.0, self._cor(vermelho, 60))
        g.setColorAt(0.5, self._cor(self._cores[2], 30))
        g.setColorAt(1.0, self._cor(vermelho, 0))
        q.fillRect(0, 0, w, h, g)

    def _static_bolhas(self, q, w, h) -> None:
        # Reflexos de vidro suaves (Y2K).
        branco = self._cores[0]
        for cx, cy, r in ((w * 0.2, h * 0.25, w * 0.28),
                          (w * 0.85, h * 0.7, w * 0.3)):
            g = QRadialGradient(cx, cy, r)
            g.setColorAt(0, self._cor(branco, 70))
            g.setColorAt(1, self._cor(branco, 0))
            q.fillRect(0, 0, w, h, g)

    def _static_vazio(self, q, w, h) -> None:
        # Punpun: quase nada — uma régua horizontal fantasma.
        q.setPen(QPen(self._cor(self._cores[0], 70)))
        q.drawLine(0, int(h * 0.5), w, int(h * 0.5))

    # ------------------------------------------------------------------
    # Motivos — parte ANIMADA (leve, por quadro)
    # ------------------------------------------------------------------
    def _anim_chuva(self, p, w, h) -> None:
        cols = min(len(self._part), max(8, w // 26))
        step = w / cols
        head, mid, dim = self._cores
        tt = self._t * 0.02
        cell = 15
        p.setPen(Qt.PenStyle.NoPen)
        for i in range(cols):
            x, base, spd, siz, ph = self._part[i]
            yhead = ((base + tt * spd) % 1.0) * (h + 120) - 60
            cx = int(i * step + step * 0.35)
            for k in range(6):
                yy = yhead - k * cell
                if yy < -cell or yy > h:
                    continue
                cor = head if k == 0 else (mid if k < 3 else dim)
                p.fillRect(cx, int(yy), 3, cell - 4,
                           self._cor(cor, max(28, 230 - k * 40)))

    def _anim_grid(self, p, w, h) -> None:
        cya = self._cores[1]
        hy = h * 0.52
        pen = QPen(self._cor(cya, 90))
        pen.setWidth(1)
        p.setPen(pen)
        off = (self._t * 0.012) % 1.0
        for k in range(1, 12):
            f = (k + off) / 12.0
            y = hy + (h - hy) * f * f
            p.drawLine(QPointF(0, y), QPointF(w, y))

    def _anim_coracoes(self, p, w, h) -> None:
        coral, branco = self._cores[0], self._cores[1]
        tt = self._t * 0.014
        for i, (x, base, spd, siz, ph) in enumerate(self._part):
            y = (1 - ((base + tt * spd) % 1.0)) * h
            xx = x * w + math.sin(tt * 2 + ph) * 16
            s = 10 + siz * 14
            cor = coral if i % 3 else branco
            self._coracao(p, xx, y, s, self._cor(cor, 60 + int(siz * 70)))

    def _anim_estrelas(self, p, w, h) -> None:
        brilho, rosa, escuro = self._cores
        tt = self._t * 0.01
        for i, (x, base, spd, siz, ph) in enumerate(self._part):
            y = ((base + tt * spd) % 1.0) * h
            xx = x * w + math.sin(tt + ph) * 8
            tw = 0.5 + 0.5 * math.sin(self._t * 0.12 + ph)
            s = 3 + siz * 5
            cor = brilho if i % 2 else rosa
            self._estrela(p, xx, y, s, self._cor(cor, int(50 + tw * 150)))

    def _anim_sintetizador(self, p, w, h) -> None:
        cya, lav = self._cores[0], self._cores[1]
        p.setPen(Qt.PenStyle.NoPen)
        tt = self._t * 0.02
        for i, (x, base, spd, siz, ph) in enumerate(self._part):
            y = (1 - ((base + tt * spd) % 1.0)) * h
            xx = x * w + math.sin(tt + ph) * 10
            cor = cya if i % 2 else lav
            r = 2 + siz * 3
            p.setBrush(self._cor(cor, 120 + int(siz * 100)))
            p.drawEllipse(QPointF(xx, y), r, r)
        sy = (self._t * 2) % (h + 40) - 20
        p.fillRect(0, int(sy), w, 2, self._cor(cya, 45))

    def _anim_matriz(self, p, w, h) -> None:
        verde = self._cores[2]
        # Alguns pixels piscam em verde-tela.
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(self._cor(QColor("#00FF00"), 150))
        fase = self._t // 6
        for i, (x, base, spd, siz, ph) in enumerate(self._part):
            if (fase + i) % 5 != 0:
                continue
            p.drawEllipse(int(x * w), int(base * h), 3, 3)
        sy = (self._t * 3) % (h + 20) - 10
        p.fillRect(0, int(sy), w, 11, self._cor(verde, 26))

    def _anim_brasas(self, p, w, h) -> None:
        faisca, meio = self._cores[0], self._cores[1]
        tt = self._t * 0.016
        p.setPen(Qt.PenStyle.NoPen)
        for i, (x, base, spd, siz, ph) in enumerate(self._part):
            y = (1 - ((base + tt * spd) % 1.0)) * h
            xx = x * w + math.sin(tt * 1.5 + ph) * 14
            r = 1.5 + siz * 2.5
            vida = (base + tt * spd) % 1.0  # some ao subir
            cor = faisca if i % 2 else meio
            p.setBrush(self._cor(cor, int(30 + (1 - vida) * 170)))
            p.drawEllipse(QPointF(xx, y), r, r)

    def _anim_bolhas(self, p, w, h) -> None:
        branco, azul = self._cores[0], self._cores[1]
        tt = self._t * 0.012
        for i, (x, base, spd, siz, ph) in enumerate(self._part):
            y = (1 - ((base + tt * spd) % 1.0)) * (h + 60) - 30
            xx = x * w + math.sin(tt * 1.4 + ph) * 18
            r = 6 + siz * 20
            p.setPen(QPen(self._cor(azul, 70)))
            p.setBrush(self._cor(branco, 50))
            p.drawEllipse(QPointF(xx, y), r, r)
            p.setPen(Qt.PenStyle.NoPen)
            p.setBrush(self._cor(branco, 150))
            p.drawEllipse(QPointF(xx - r * 0.3, y - r * 0.3), r * 0.22, r * 0.22)

    def _anim_vazio(self, p, w, h) -> None:
        # Um único ponto solitário cruzando bem devagar.
        amarelo = self._cores[1]
        x = ((self._t * 0.6) % (w + 40)) - 20
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(self._cor(amarelo, 90))
        p.drawEllipse(QPointF(x, h * 0.5), 3, 3)


class BarraStatus(QStatusBar):
    """Barra de status com suporte opcional a textos em caixa alta."""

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
        "Bocchi": """
        QFrame#miniContainer {
            background-color: #FFF0F5;
            border: 2px dotted #FFB6C1;
            border-radius: 18px;
        }
        QLabel#miniCapa {
            background-color: #FFFFFF;
            border: 2px dotted #FFB6C1;
            border-radius: 0px;
            color: #89CFF0;
            font-size: 17px;
            font-weight: bold;
        }
        QLabel#miniTitulo {
            background-color: transparent;
            color: #89CFF0;
            font-family: "DejaVu Sans", "Segoe UI", "Arial", sans-serif;
            font-size: 14px;
            font-weight: bold;
        }
        QPushButton {
            background-color: #FFB6C1;
            color: #89CFF0;
            border: 2px solid #FF9EB5;
            border-radius: 12px;
            padding: 0px;
            font-family: "DejaVu Sans", "Segoe UI", "Arial", sans-serif;
            font-size: 14px;
            font-weight: bold;
        }
        QPushButton:hover {
            background-color: #FF9EB5;
            color: #FFFFFF;
        }
        QPushButton:pressed {
            background-color: #FF8FAB;
            color: #FFFFFF;
        }
        """,
        "Oyasumi Punpun": """
        QFrame#miniContainer {
            background-color: #1E1E1E;
            border: 1px solid #4B5563;
            border-radius: 2px;
        }
        QLabel#miniCapa {
            background-color: #232323;
            border: 1px solid #4B5563;
            border-radius: 0px;
            color: #D1D5DB;
            font-size: 17px;
        }
        QLabel#miniTitulo {
            background-color: transparent;
            color: #D1D5DB;
            font-family: "Times New Roman", "Georgia", serif;
            font-size: 14px;
        }
        QPushButton {
            background-color: #1E1E1E;
            color: #D1D5DB;
            border: 1px solid #4B5563;
            border-radius: 0px;
            padding: 0px;
            font-family: "Times New Roman", "Georgia", serif;
            font-size: 14px;
        }
        QPushButton:hover {
            background-color: #333333;
            color: #FFFFFF;
        }
        QPushButton:pressed {
            background-color: #444444;
            color: #FFFFFF;
        }
        """,
        "Hotline Miami": """
        QFrame#miniContainer {
            background-color: #240F3D;
            border: 2px solid #FF00FF;
            border-radius: 0px;
        }
        QLabel#miniCapa {
            background-color: #12061F;
            border: 2px solid #00FFFF;
            border-radius: 0px;
            color: #FF00FF;
            font-size: 17px;
            font-weight: bold;
        }
        QLabel#miniTitulo {
            background-color: transparent;
            color: #FF00FF;
            font-family: "DejaVu Sans Mono", "Consolas", monospace;
            font-size: 14px;
            font-weight: bold;
        }
        QPushButton {
            background-color: #240F3D;
            color: #00FFFF;
            border: 2px solid #FF00FF;
            border-radius: 0px;
            padding: 0px;
            font-family: "DejaVu Sans Mono", "Consolas", monospace;
            font-size: 14px;
            font-weight: bold;
        }
        QPushButton:hover {
            background-color: #FF00FF;
            color: #1A0B2E;
        }
        QPushButton:pressed {
            background-color: #00FFFF;
            color: #1A0B2E;
        }
        """,
        "DDLC": """
        QFrame#miniContainer {
            background-color: #FFC0CB;
            border: 2px solid #4B0082;
            border-radius: 2px;
        }
        QLabel#miniCapa {
            background-color: #FFF5F7;
            border: 2px solid #4B0082;
            border-radius: 0px;
            color: #4B0082;
            font-size: 17px;
            font-weight: bold;
        }
        QLabel#miniTitulo {
            background-color: transparent;
            color: #4B0082;
            font-family: "Arial", "DejaVu Sans", sans-serif;
            font-size: 14px;
            font-weight: bold;
        }
        QPushButton {
            background-color: #FFB6C1;
            color: #4B0082;
            border: 2px solid #4B0082;
            border-radius: 2px;
            padding: 0px;
            font-family: "Arial", "DejaVu Sans", sans-serif;
            font-size: 14px;
            font-weight: bold;
        }
        QPushButton:hover {
            background-color: #FFA6B9;
            color: #4B0082;
        }
        QPushButton:pressed {
            background-color: #FF6961;
            color: #FFFFFF;
        }
        """,
        "Neon Synth": """
        QFrame#miniContainer {
            background-color: #0D0D1A;
            border: 2px solid #E0B0FF;
            border-radius: 4px;
        }
        QLabel#miniCapa {
            background-color: #0D0D1A;
            border: 2px solid #E0B0FF;
            border-radius: 0px;
            color: #E0B0FF;
            font-size: 17px;
            font-weight: bold;
        }
        QLabel#miniTitulo {
            background-color: transparent;
            color: #E0B0FF;
            font-family: "DejaVu Sans Mono", "Consolas", monospace;
            font-size: 14px;
            font-weight: bold;
        }
        QPushButton {
            background-color: #0A0A14;
            color: #E0B0FF;
            border: 2px solid #E0B0FF;
            border-radius: 4px;
            padding: 0px;
            font-family: "DejaVu Sans Mono", "Consolas", monospace;
            font-size: 14px;
            font-weight: bold;
        }
        QPushButton:hover {
            background-color: #E0B0FF;
            color: #0A0A14;
        }
        QPushButton:pressed {
            background-color: #00FFFF;
            color: #0A0A14;
        }
        """,
        "Matrix": """
        QFrame#miniContainer {
            background-color: #000000;
            border: 1px solid #00FF00;
            border-radius: 0px;
        }
        QLabel#miniCapa {
            background-color: #000000;
            border: 1px solid #00FF00;
            border-radius: 0px;
            color: #00FF00;
            font-size: 17px;
            font-weight: bold;
        }
        QLabel#miniTitulo {
            background-color: transparent;
            color: #00FF00;
            font-family: "DejaVu Sans Mono", "Consolas", monospace;
            font-size: 14px;
            font-weight: bold;
        }
        QPushButton {
            background-color: #000000;
            color: #00FF00;
            border: 1px solid #00FF00;
            border-radius: 0px;
            padding: 0px;
            font-family: "DejaVu Sans Mono", "Consolas", monospace;
            font-size: 14px;
            font-weight: bold;
        }
        QPushButton:hover {
            background-color: #00FF00;
            color: #000000;
        }
        QPushButton:pressed {
            background-color: #008800;
            color: #000000;
        }
        """,
        "LCD": """
        QFrame#miniContainer {
            background-color: #8bac0f;
            border: 4px solid #000000;
            border-radius: 0px;
        }
        QLabel#miniCapa {
            background-color: #000000;
            border: 4px solid #000000;
            border-radius: 0px;
            color: #8bac0f;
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
            background-color: #A3C414;
            color: #000000;
        }
        QPushButton:pressed {
            background-color: #000000;
            color: #8bac0f;
        }
        
        """,
        "Red Blood": """
        QFrame#miniContainer {
            background-color: #000000;
            border: 1px solid #FF0000;
            border-radius: 2px;
        }
        QLabel#miniCapa {
            background-color: #0A0A0A;
            border: 1px solid #FF0000;
            border-radius: 0px;
            color: #FF3333;
            font-size: 17px;
            font-weight: bold;
        }
        QLabel#miniTitulo {
            background-color: transparent;
            color: #FF3333;
            font-family: "DejaVu Sans Mono", "Consolas", monospace;
            font-size: 14px;
            font-weight: bold;
        }
        QPushButton {
            background-color: #330000;
            color: #FF3333;
            border: 1px solid #FF0000;
            border-radius: 2px;
            padding: 0px;
            font-family: "DejaVu Sans Mono", "Consolas", monospace;
            font-size: 14px;
            font-weight: bold;
        }
        QPushButton:hover {
            background-color: #FF0000;
            color: #000000;
        }
        QPushButton:pressed {
            background-color: #8B0000;
            color: #FFFFFF;
        }
        """,
        "Y2K": """
        QFrame#miniContainer {
            background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #D6F0FF, stop:1 #AEE2FF);
            border: 2px solid #FFFFFF;
            border-radius: 14px;
        }
        QLabel#miniCapa {
            background-color: rgba(255, 255, 255, 0.85);
            border: 2px solid #FFFFFF;
            border-radius: 10px;
            color: #2E8BFF;
            font-size: 17px;
            font-weight: bold;
        }
        QLabel#miniTitulo {
            background-color: transparent;
            color: #17314D;
            font-family: "GoodLookingFont", "Verdana", sans-serif;
            font-size: 14px;
            font-weight: bold;
        }
        QPushButton {
            background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #FFFFFF, stop:0.5 #DCEEFF, stop:0.51 #B9DAFF, stop:1 #99C7FF);
            color: #17314D;
            border: 1px solid #FFFFFF;
            border-radius: 12px;
            padding: 0px;
            font-weight: bold;
        }
        QPushButton:hover {
            background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #FFFFFF, stop:0.5 #F0DEFF, stop:1 #C79BFF);
            color: #3A1D5C;
        }
        QPushButton:pressed {
            background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                stop:0 #99C7FF, stop:1 #FFFFFF);
            color: #17314D;
        }
        """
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

        self._tema_atual = "Bocchi"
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

        self.aplicar_tema("Bocchi")
        self._atualizar_titulo()

    def aplicar_tema(self, nome: str) -> None:
        """Aplica ao MiniPlayer as cores e a tipografia do tema atual."""
        if nome not in self.CSS_TEMAS:
            nome = "Bocchi"
        self._tema_atual = nome
        self.setStyleSheet(self.CSS_TEMAS[nome])
        self._atualizar_titulo()

    def definir_musica(self, titulo: str, capa=None) -> None:
        """Atualiza a capa e o título exibidos no MiniPlayer."""
        self._titulo_completo = titulo or "Nenhuma música"
        self._atualizar_titulo()

        if capa is not None and not capa.isNull():
            self.capa.clear()
            self.capa.setPixmap(_capa_quadrada(capa, self.capa.width()))
        else:
            self.capa.clear()
            self.capa.setText("LILY")

    def definir_tocando(self, tocando: bool) -> None:
        """Sincroniza o símbolo e a dica do botão Play/Pause."""
        self.botao_play.setText("⏸" if tocando else "▶")
        self.botao_play.setToolTip("Pausar" if tocando else "Tocar")

    def _atualizar_titulo(self) -> None:
        texto = self._titulo_completo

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
    """Janela principal da Lily com sete layouts alternáveis."""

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
        self.nome_tela_atual = "Bocchi"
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

        # Lembrete único de apoio, alguns segundos depois de abrir.
        QTimer.singleShot(8000, self._talvez_lembrar_apoio)

    def _talvez_lembrar_apoio(self) -> None:
        """Mostra, uma única vez na vida, o convite pra apoiar o Lily."""
        if not hora_de_lembrar(self.config.dados):
            self.config.salvar()  # guarda a data do primeiro uso
            return
        self.config.salvar()
        caixa = QMessageBox(self)
        caixa.setWindowTitle("Apoiar o Lily")
        caixa.setText("Curtindo o Lily?")
        caixa.setInformativeText(
            "Ele é grátis, sem anúncio e feito por uma pessoa só. "
            "Se ele faz parte do seu dia, dá pra me pagar um café. "
            "Este aviso não aparece de novo."
        )
        apoiar = caixa.addButton("☕ Apoiar", QMessageBox.ButtonRole.AcceptRole)
        caixa.addButton("Agora não", QMessageBox.ButtonRole.RejectRole)
        caixa.exec()
        if caixa.clickedButton() is apoiar:
            abrir_apoio()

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
        # Altura mínima de 700: abaixo disso as telas com capa grande e tudo
        # empilhado (Bocchi, DDLC) não cabem e os widgets se sobrepõem.
        self.setMinimumSize(860, 700)
        self.setStatusBar(BarraStatus(self))

        central = FundoTematico()
        self.fundo = central
        self.setCentralWidget(central)

        raiz = QVBoxLayout(central)
        raiz.setContentsMargins(12, 12, 12, 12)
        raiz.setSpacing(10)

        # A barra superior (relógio, volume e tema) é compartilhada pelas
        # sete telas.
        raiz.addWidget(self._criar_barra_superior())

        # O restante da janela muda de layout conforme o tema.
        self.stack = QStackedWidget()
        self.stack.addWidget(self._criar_tela_bocchi())
        self.stack.addWidget(self._criar_tela_punpun())
        self.stack.addWidget(self._criar_tela_hotline())
        self.stack.addWidget(self._criar_tela_ddlc())
        self.stack.addWidget(self._criar_tela_neon_synth())
        self.stack.addWidget(self._criar_tela_matrix())
        self.stack.addWidget(self._criar_tela_red_blood())
        self.stack.addWidget(self._criar_tela_lcd())
        self.stack.addWidget(self._criar_tela_y2k())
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
        logo.setObjectName("logo")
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
        # Delegate "styled": sem ele o Qt desenha o item sob o mouse com um
        # preto fixo, ignorando o tema (texto escuro sumia no LCD/DDLC/Y2K).
        self.combo_tema.setItemDelegate(QStyledItemDelegate(self.combo_tema))
        self.combo_tema.addItems(list(TEMAS.keys()))
        self.combo_tema.setFixedWidth(155)

        self.botao_minimizar = QPushButton("MINIMIZAR")
        self.botao_minimizar.setObjectName("botaoMinimizar")
        self.botao_minimizar.setToolTip(
            "Ocultar a janela principal e abrir o MiniPlayer"
        )
        self.botao_minimizar.setCursor(Qt.CursorShape.PointingHandCursor)

        # Botão de apoio: usa o mesmo estilo do MINIMIZAR em todos os temas.
        self.botao_apoio = QPushButton("☕")
        self.botao_apoio.setObjectName("botaoApoio")
        self.botao_apoio.setToolTip(
            "Apoiar o Lily: ele é grátis e feito por uma pessoa só"
        )
        self.botao_apoio.setCursor(Qt.CursorShape.PointingHandCursor)
        self.botao_apoio.clicked.connect(abrir_apoio)

        layout.addWidget(rotulo_volume)
        layout.addWidget(self.barra_volume)
        layout.addSpacing(12)
        layout.addWidget(rotulo_tema)
        layout.addWidget(self.combo_tema)
        layout.addSpacing(4)
        layout.addWidget(self.botao_apoio)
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
    # Componentes comuns às sete telas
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
        self._preparar_lista(tela["lista_playlists"])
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

        tela["tempo_atual"] = QLabel("0:00")
        tela["tempo_atual"].setObjectName("tempo")
        tela["tempo_total"] = QLabel("0:00")
        tela["tempo_total"].setObjectName("tempo")
        tela["tempo_total"].setAlignment(
            Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter
        )

        textos = {
            "Bocchi": {
                "anterior": "Anterior",
                "play": "Tocar",
                "parar": "Parar",
                "proxima": "Próxima",
                "embaralhar": "Embaralhar",
            },
            "Oyasumi Punpun": {
                "anterior": "Anterior",
                "play": "Tocar",
                "parar": "Parar",
                "proxima": "Próxima",
                "embaralhar": "Aleatório",
            },
            "Hotline Miami": {
                "anterior": "◀◀",
                "play": "▶",
                "parar": "■",
                "proxima": "▶▶",
                "embaralhar": "⇄",
            },
            "DDLC": {
                "anterior": "Anterior",
                "play": "Tocar",
                "parar": "Parar",
                "proxima": "Próxima",
                "embaralhar": "Embaralhar",
            },
            "Neon Synth": {
                "anterior": "[ PREV ]",
                "play": "[ PLAY ]",
                "parar": "[ STOP ]",
                "proxima": "[ NEXT ]",
                "embaralhar": "[ SHUFFLE ]",
            },
            "Matrix": {
                "anterior": "[ PREV ]",
                "play": "[ PLAY ]",
                "parar": "[ STOP ]",
                "proxima": "[ NEXT ]",
                "embaralhar": "[ SHUFFLE ]",
            },
            "Red Blood": {
                "anterior": "[ PREV ]",
                "play": "[ PLAY ]",
                "parar": "[ STOP ]",
                "proxima": "[ NEXT ]",
                "embaralhar": "[ SHUFFLE ]",
            },
            "LCD": {
                "anterior": "◀◀",
                "play": "▶",
                "parar": "■",
                "proxima": "▶▶",
                "embaralhar": "⇄",
            },
            "Y2K": {
                "anterior": "Anterior",
                "play": "Tocar",
                "parar": "Parar",
                "proxima": "Próxima",
                "embaralhar": "Shuffle",
            },
        }

        alturas = {
            "Bocchi": 44,
            "Oyasumi Punpun": 32,
            "Hotline Miami": 52,
            "DDLC": 38,
            "Neon Synth": 38,
            "Matrix": 34,
            "Red Blood": 34,
            "LCD": 38,
            "Y2K": 44,
        }
        larguras = {
            "Bocchi": 92,
            "Oyasumi Punpun": 64,
            "Hotline Miami": 66,
            "DDLC": 82,
            "Neon Synth": 68,
            "Matrix": 74,
            "Red Blood": 74,
            "LCD": 52,
            "Y2K": 96,
        }

        for chave, texto in textos[nome].items():
            botao = QPushButton(texto)
            botao.setObjectName("botaoControle")
            botao.setMinimumHeight(alturas[nome])
            botao.setMinimumWidth(larguras[nome])

            if chave == "play":
                fonte = botao.font()
                fonte.setBold(True)
                botao.setFont(fonte)

            # Garante que o rótulo nunca seja cortado: o piso de largura
            # passa a ser o maior entre o valor do tema e o que a fonte exige.
            preciso = botao.fontMetrics().horizontalAdvance(texto) + 30
            botao.setMinimumWidth(max(larguras[nome], preciso))

            botao.setCursor(Qt.CursorShape.PointingHandCursor)
            tela[f"botao_{chave}"] = botao

        return tela

    @staticmethod
    def _preparar_lista(lista: QListWidget) -> None:
        """Ajustes comuns a todas as listas: sem rolagem horizontal, nomes
        longos truncados com reticências e rolagem vertical suave."""
        lista.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )
        lista.setTextElideMode(Qt.TextElideMode.ElideRight)
        lista.setWordWrap(False)
        lista.setUniformItemSizes(True)
        lista.setVerticalScrollMode(QListWidget.ScrollMode.ScrollPerPixel)

    @staticmethod
    def _texto_auxiliar(nome: str, tipo: str) -> str:
        """Textos dos botões auxiliares variam conforme o layout."""
        textos = {
            "Bocchi": {
                "adicionar_pasta": "Adicionar pasta",
                "limpar_fila": "Limpar fila",
            },
            "Oyasumi Punpun": {
                "adicionar_pasta": "Adicionar pasta",
                "limpar_fila": "Limpar fila",
            },
            "Hotline Miami": {
                "adicionar_pasta": "+ PASTA",
                "limpar_fila": "LIMPAR",
            },
            "DDLC": {
                "adicionar_pasta": "Adicionar pasta",
                "limpar_fila": "Limpar fila",
            },
            "Neon Synth": {
                "adicionar_pasta": "[ ADD FOLDER ]",
                "limpar_fila": "[ CLEAR ]",
            },
            "Matrix": {
                "adicionar_pasta": "[ ADD FOLDER ]",
                "limpar_fila": "[ CLEAR ]",
            },
            "Red Blood": {
                "adicionar_pasta": "[ ADD FOLDER ]",
                "limpar_fila": "[ CLEAR ]",
            },
            "LCD": {
                "adicionar_pasta": "+ PASTA",
                "limpar_fila": "LIMPAR",
            },
            "Y2K": {
                "adicionar_pasta": "Adicionar pasta",
                "limpar_fila": "Limpar fila",
            },
        }
        return textos[nome][tipo]

    @staticmethod
    def _configurar_botao_auxiliar(botao: QPushButton, nome: str) -> None:
        """Aplica o estilo de botão auxiliar adequado à tela."""
        botao.setObjectName("botaoAuxiliar")
        botao.setCursor(Qt.CursorShape.PointingHandCursor)
        botao.setMinimumHeight(34 if nome != "Oyasumi Punpun" else 30)

    @staticmethod
    def _texto_aba(nome: str, tipo: str) -> str:
        if nome in {"Hotline Miami", "Neon Synth", "Matrix", "Red Blood"}:
            return "BIBLIOTECA" if tipo == "biblioteca" else "FILA"
        if nome == "LCD":
            return "BIB" if tipo == "biblioteca" else "FILA"
        return "Biblioteca" if tipo == "biblioteca" else "Fila"

    @staticmethod
    def _texto_visor(tela: dict, texto: str) -> str:
        """Mantém os títulos como estão, sem forçar caixa alta."""
        return texto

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
        self._preparar_lista(tela["lista_biblioteca"])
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
        self._preparar_lista(tela["lista_fila"])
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

    def _criar_linha_botoes(
        self,
        tela: dict,
        nome: str,
        centralizar: bool = True,
        expandir: bool = True,
    ) -> QHBoxLayout:
        """Cria a linha de controles com espaçamento adequado ao tema."""
        espacos = {
            "Bocchi": 12,
            "Oyasumi Punpun": 6,
            "Hotline Miami": 10,
            "DDLC": 10,
            "Neon Synth": 8,
        }
        linha = QHBoxLayout()
        linha.setSpacing(espacos.get(nome, 8))

        if centralizar:
            linha.addStretch()

        for chave in ("anterior", "play", "parar", "proxima", "embaralhar"):
            linha.addWidget(tela[f"botao_{chave}"])

        if expandir:
            linha.addStretch()
        return linha

    def _criar_painel_playlists(
        self,
        tela: dict,
        titulo: str,
        altura_lista: int | None = None,
    ) -> QWidget:
        """Monta o painel reutilizável de playlists."""
        painel = QWidget()
        layout = QVBoxLayout(painel)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(6)

        rotulo = QLabel(titulo)
        rotulo.setObjectName("tituloPainel")
        layout.addWidget(rotulo)

        if altura_lista is not None:
            tela["lista_playlists"].setFixedHeight(altura_lista)
            layout.addWidget(tela["lista_playlists"])
        else:
            layout.addWidget(tela["lista_playlists"], 1)

        layout.addWidget(tela["botao_adicionar_pasta"])
        return painel

    # ------------------------------------------------------------------
    # Telas
    # ------------------------------------------------------------------
    def _criar_tela_bocchi(self) -> QWidget:
        """Capa centralizada no topo e listas abaixo, com visual pastel."""
        tela = self._criar_componentes_tela("Bocchi")
        pagina = QWidget()
        pagina.setObjectName("paginaBocchi")

        raiz = QVBoxLayout(pagina)
        raiz.setContentsMargins(20, 16, 20, 16)
        raiz.setSpacing(10)

        tela["capa"].setFixedSize(210, 210)
        raiz.addWidget(tela["capa"], 0, Qt.AlignmentFlag.AlignHCenter)

        tela["titulo_musica"].setAlignment(Qt.AlignmentFlag.AlignCenter)
        tela["artista_musica"].setAlignment(Qt.AlignmentFlag.AlignCenter)
        raiz.addWidget(tela["titulo_musica"])
        raiz.addWidget(tela["artista_musica"])
        raiz.addLayout(self._criar_linha_progresso(tela))
        raiz.addLayout(self._criar_linha_botoes(tela, "Bocchi"))

        inferior = QHBoxLayout()
        inferior.setSpacing(14)
        painel = self._criar_painel_playlists(tela, "Playlists")
        painel.setFixedWidth(210)
        inferior.addWidget(painel)
        inferior.addWidget(tela["abas"], 1)
        raiz.addLayout(inferior, 1)

        tela["pagina"] = pagina
        self.telas["Bocchi"] = tela
        return pagina

    def _criar_tela_punpun(self) -> QWidget:
        """Capa à esquerda, lista à direita e muito espaço vazio."""
        tela = self._criar_componentes_tela("Oyasumi Punpun")
        pagina = QWidget()
        pagina.setObjectName("paginaPunpun")

        raiz = QHBoxLayout(pagina)
        raiz.setContentsMargins(44, 20, 44, 20)
        raiz.setSpacing(56)

        esquerda_widget = QWidget()
        esquerda_widget.setMinimumWidth(360)
        esquerda = QVBoxLayout(esquerda_widget)
        esquerda.setContentsMargins(0, 0, 0, 0)
        esquerda.setSpacing(6)

        tela["capa"].setFixedSize(200, 200)
        esquerda.addWidget(tela["capa"], 0, Qt.AlignmentFlag.AlignLeft)
        tela["titulo_musica"].setAlignment(Qt.AlignmentFlag.AlignLeft)
        tela["artista_musica"].setAlignment(Qt.AlignmentFlag.AlignLeft)
        esquerda.addWidget(tela["titulo_musica"])
        esquerda.addWidget(tela["artista_musica"])
        esquerda.addSpacing(4)
        esquerda.addLayout(self._criar_linha_progresso(tela))
        esquerda.addLayout(
            self._criar_linha_botoes(
                tela,
                "Oyasumi Punpun",
                centralizar=False,
                expandir=False,
            )
        )
        esquerda.addSpacing(10)
        esquerda.addWidget(
            self._criar_painel_playlists(
                tela,
                "Playlists",
                altura_lista=70,
            )
        )
        esquerda.addStretch(1)

        direita = QVBoxLayout()
        direita.setSpacing(10)
        direita.addWidget(tela["abas"], 1)

        raiz.addWidget(esquerda_widget, 0)
        raiz.addLayout(direita, 1)

        tela["pagina"] = pagina
        self.telas["Oyasumi Punpun"] = tela
        return pagina

    def _criar_tela_hotline(self) -> QWidget:
        """Arcade oitentista: capa gigante, lista dominante e controles neon."""
        tela = self._criar_componentes_tela("Hotline Miami")
        pagina = QWidget()
        pagina.setObjectName("paginaHotline")

        # A lista de playlists continua existindo para o estado global, mas
        # fica oculta: o Hotline usa o seletor compacto do topo.
        tela["lista_playlists"].setParent(pagina)
        tela["lista_playlists"].hide()

        raiz = QVBoxLayout(pagina)
        raiz.setContentsMargins(12, 12, 12, 12)
        raiz.setSpacing(8)

        # Topo heroico: capa e título bem maiores que nos outros temas.
        hero = QFrame()
        hero.setObjectName("topoHotline")
        topo = QHBoxLayout(hero)
        topo.setContentsMargins(14, 12, 14, 12)
        topo.setSpacing(16)

        tela["capa"].setFixedSize(144, 144)
        topo.addWidget(tela["capa"], 0, Qt.AlignmentFlag.AlignVCenter)

        info = QVBoxLayout()
        info.setSpacing(4)
        tela["titulo_musica"].setObjectName("tituloHotline")
        tela["titulo_musica"].setAlignment(Qt.AlignmentFlag.AlignLeft)
        tela["artista_musica"].setObjectName("artistaHotline")
        tela["artista_musica"].setAlignment(Qt.AlignmentFlag.AlignLeft)
        info.addWidget(tela["titulo_musica"])
        info.addWidget(tela["artista_musica"])
        info.addLayout(self._criar_linha_progresso(tela))

        # O painel lateral de playlists não existe neste layout: a troca
        # de pasta fica em um seletor compacto dentro do topo.
        linha_playlist = QHBoxLayout()
        linha_playlist.setSpacing(8)
        rotulo_playlist = QLabel("PLAYLIST")
        rotulo_playlist.setObjectName("tituloHotlinePainel")
        tela["combo_playlist"] = QComboBox()
        tela["combo_playlist"].setItemDelegate(
            QStyledItemDelegate(tela["combo_playlist"])
        )
        tela["combo_playlist"].setObjectName("comboPlaylistHotline")
        tela["combo_playlist"].setMinimumWidth(180)
        tela["combo_playlist"].setToolTip(
            "Troque a playlist exibida na Biblioteca."
        )
        tela["combo_playlist"].currentIndexChanged.connect(
            lambda _indice, combo=tela["combo_playlist"]:
                self._selecionar_playlist_combo(combo)
        )
        linha_playlist.addWidget(rotulo_playlist)
        linha_playlist.addWidget(tela["combo_playlist"], 1)
        linha_playlist.addWidget(tela["botao_adicionar_pasta"])
        info.addLayout(linha_playlist)
        topo.addLayout(info, 1)
        raiz.addWidget(hero)

        # A lista de músicas ocupa todo o espaço restante da tela.
        raiz.addWidget(tela["abas"], 1)

        # Controles grandes em uma única linha, com moldura ciano e botões
        # magenta. O frame tem nome próprio para não afetar o Neon Synth.
        controles = QFrame()
        controles.setObjectName("barraHotlineArcade")
        linha_controles = QHBoxLayout(controles)
        linha_controles.setContentsMargins(14, 10, 14, 10)
        linha_controles.setSpacing(0)

        for chave in ("anterior", "play", "parar", "proxima", "embaralhar"):
            botao = tela[f"botao_{chave}"]
            botao.setMinimumSize(88, 56)

        tela["botao_play"].setMinimumWidth(116)
        linha_controles.addLayout(
            self._criar_linha_botoes(tela, "Hotline Miami")
        )
        raiz.addWidget(controles, 0)

        tela["pagina"] = pagina
        self.telas["Hotline Miami"] = tela
        return pagina

    def _criar_tela_ddlc(self) -> QWidget:
        """Capa centralizada e botões quadrados, no clima de romance/terror."""
        tela = self._criar_componentes_tela("DDLC")
        pagina = QWidget()
        pagina.setObjectName("paginaDDLC")

        raiz = QVBoxLayout(pagina)
        raiz.setContentsMargins(20, 16, 20, 16)
        raiz.setSpacing(9)

        tela["capa"].setFixedSize(190, 190)
        raiz.addWidget(tela["capa"], 0, Qt.AlignmentFlag.AlignHCenter)

        tela["titulo_musica"].setAlignment(Qt.AlignmentFlag.AlignCenter)
        tela["artista_musica"].setAlignment(Qt.AlignmentFlag.AlignCenter)
        raiz.addWidget(tela["titulo_musica"])
        raiz.addWidget(tela["artista_musica"])
        raiz.addLayout(self._criar_linha_progresso(tela))
        raiz.addLayout(self._criar_linha_botoes(tela, "DDLC"))

        inferior = QHBoxLayout()
        inferior.setSpacing(14)
        inferior.addWidget(tela["abas"], 1)
        painel = self._criar_painel_playlists(tela, "Playlists")
        painel.setFixedWidth(190)
        inferior.addWidget(painel)
        raiz.addLayout(inferior, 1)

        tela["pagina"] = pagina
        self.telas["DDLC"] = tela
        return pagina

    def _criar_tela_neon_synth(self) -> QWidget:
        """Terminal cyberpunk: controles no topo e lista em tela cheia."""
        tela = self._criar_componentes_tela("Neon Synth")
        pagina = QWidget()
        pagina.setObjectName("paginaNeonSynth")

        raiz = QVBoxLayout(pagina)
        raiz.setContentsMargins(12, 12, 12, 12)
        raiz.setSpacing(8)

        barra = QFrame()
        barra.setObjectName("barraControles")
        topo = QHBoxLayout(barra)
        topo.setContentsMargins(10, 10, 10, 10)
        topo.setSpacing(12)

        tela["capa"].setFixedSize(72, 72)
        topo.addWidget(tela["capa"], 0, Qt.AlignmentFlag.AlignVCenter)

        info = QVBoxLayout()
        info.setSpacing(2)
        tela["titulo_musica"].setAlignment(Qt.AlignmentFlag.AlignLeft)
        tela["artista_musica"].setAlignment(Qt.AlignmentFlag.AlignLeft)
        info.addWidget(tela["titulo_musica"])
        info.addWidget(tela["artista_musica"])
        info.addLayout(self._criar_linha_progresso(tela))
        topo.addLayout(info, 1)

        topo.addLayout(
            self._criar_linha_botoes(
                tela,
                "Neon Synth",
                centralizar=False,
                expandir=False,
            ),
            0,
        )
        raiz.addWidget(barra)

        linha_playlists = QHBoxLayout()
        linha_playlists.setSpacing(8)
        rotulo = QLabel("PLAYLISTS")
        rotulo.setObjectName("tituloPainel")
        linha_playlists.addWidget(rotulo)
        tela["lista_playlists"].setFixedHeight(70)
        linha_playlists.addWidget(tela["lista_playlists"], 1)
        linha_playlists.addWidget(tela["botao_adicionar_pasta"])
        raiz.addLayout(linha_playlists)

        # A lista de músicas ocupa todo o restante da tela.
        raiz.addWidget(tela["abas"], 1)

        tela["pagina"] = pagina
        self.telas["Neon Synth"] = tela
        return pagina

    def _criar_tela_matrix(self) -> QWidget:
        return self._criar_tela_estilo_matrix("Matrix")

    def _criar_tela_red_blood(self) -> QWidget:
        """O tema Red Blood reaproveita o layout do Matrix."""
        return self._criar_tela_estilo_matrix("Red Blood")

    def _criar_tela_estilo_matrix(self, nome: str) -> QWidget:
        """Terminal compacto com playlists à esquerda e listas à direita."""
        tela = self._criar_componentes_tela(nome)
        pagina = QWidget()
        pagina.setObjectName("pagina" + nome.replace(" ", ""))

        raiz = QHBoxLayout(pagina)
        raiz.setContentsMargins(10, 10, 10, 10)
        raiz.setSpacing(14)

        lateral = QWidget()
        lateral.setFixedWidth(240)
        lat = QVBoxLayout(lateral)
        lat.setContentsMargins(0, 0, 0, 0)
        lat.setSpacing(6)

        tela["capa"].setFixedSize(56, 56)
        lat.addWidget(tela["capa"], 0, Qt.AlignmentFlag.AlignLeft)
        lat.addWidget(tela["titulo_musica"])
        lat.addWidget(tela["artista_musica"])
        lat.addSpacing(10)

        rotulo = QLabel("> PLAYLISTS")
        rotulo.setObjectName("tituloPainel")
        lat.addWidget(rotulo)
        lat.addWidget(tela["lista_playlists"], 1)
        lat.addWidget(tela["botao_adicionar_pasta"])
        raiz.addWidget(lateral)

        direita = QVBoxLayout()
        direita.setSpacing(8)
        direita.addWidget(tela["abas"], 1)
        direita.addLayout(self._criar_linha_progresso(tela))
        direita.addLayout(
            self._criar_linha_botoes(tela, nome, centralizar=False)
        )
        raiz.addLayout(direita, 1)

        tela["pagina"] = pagina
        self.telas[nome] = tela
        return pagina

    def _criar_tela_lcd(self) -> QWidget:
        """Visor de Game Boy: listas no topo, capa central e teclas físicas."""
        tela = self._criar_componentes_tela("LCD")
        pagina = QWidget()
        pagina.setObjectName("paginaLCD")

        raiz = QVBoxLayout(pagina)
        raiz.setContentsMargins(10, 10, 10, 10)
        raiz.setSpacing(6)

        topo_widget = QWidget()
        topo_widget.setFixedHeight(170)
        topo = QHBoxLayout(topo_widget)
        topo.setContentsMargins(0, 0, 0, 0)
        topo.setSpacing(10)

        lateral = QWidget()
        lateral.setFixedWidth(200)
        lat = QVBoxLayout(lateral)
        lat.setContentsMargins(0, 0, 0, 0)
        lat.setSpacing(4)

        rotulo = QLabel("PLAYLISTS")
        rotulo.setObjectName("tituloPainel")
        lat.addWidget(rotulo)
        tela["lista_playlists"].setFixedHeight(100)
        lat.addWidget(tela["lista_playlists"])
        lat.addWidget(tela["botao_adicionar_pasta"])
        topo.addWidget(lateral)

        direita_topo = QVBoxLayout()
        direita_topo.setSpacing(4)
        tela["abas"].setFixedHeight(150)
        tela["lista_biblioteca"].setFixedHeight(100)
        tela["lista_fila"].setFixedHeight(100)
        direita_topo.addWidget(tela["abas"])
        topo.addLayout(direita_topo, 1)
        raiz.addWidget(topo_widget, 0)

        tela["capa"].setFixedSize(150, 150)
        raiz.addWidget(tela["capa"], 0, Qt.AlignmentFlag.AlignHCenter)
        tela["titulo_musica"].setAlignment(Qt.AlignmentFlag.AlignCenter)
        tela["artista_musica"].setAlignment(Qt.AlignmentFlag.AlignCenter)
        raiz.addWidget(tela["titulo_musica"])
        raiz.addWidget(tela["artista_musica"])
        raiz.addLayout(self._criar_linha_progresso(tela))
        raiz.addLayout(self._criar_linha_botoes(tela, "LCD"))
        raiz.addStretch(1)

        tela["pagina"] = pagina
        self.telas["LCD"] = tela
        return pagina

    def _criar_tela_y2k(self) -> QWidget:
        """Hero lustroso: capa grande centralizada, info e listas lado a lado."""
        tela = self._criar_componentes_tela("Y2K")
        pagina = QWidget()
        pagina.setObjectName("paginaY2K")

        raiz = QVBoxLayout(pagina)
        raiz.setContentsMargins(22, 16, 22, 16)
        raiz.setSpacing(10)

        tela["capa"].setFixedSize(200, 200)
        raiz.addWidget(tela["capa"], 0, Qt.AlignmentFlag.AlignHCenter)

        tela["titulo_musica"].setAlignment(Qt.AlignmentFlag.AlignCenter)
        tela["artista_musica"].setAlignment(Qt.AlignmentFlag.AlignCenter)
        raiz.addWidget(tela["titulo_musica"])
        raiz.addWidget(tela["artista_musica"])
        raiz.addLayout(self._criar_linha_progresso(tela))
        raiz.addLayout(self._criar_linha_botoes(tela, "Y2K"))

        inferior = QHBoxLayout()
        inferior.setSpacing(14)
        painel = self._criar_painel_playlists(tela, "Playlists")
        painel.setFixedWidth(220)
        inferior.addWidget(painel)
        inferior.addWidget(tela["abas"], 1)
        raiz.addLayout(inferior, 1)

        tela["pagina"] = pagina
        self.telas["Y2K"] = tela
        return pagina

    # ------------------------------------------------------------------
    # Sinais
    # ------------------------------------------------------------------
    def _conectar_sinais(self) -> None:
        # Conecta os widgets das sete telas aos mesmos handlers. O handler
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

        Cada tema tem uma página própria e uma estrutura de layout distinta.
        """
        nome = nome or self.tema_atual

        if nome not in TEMAS:
            nome = "Bocchi"
        css = obter_tema(nome)

        self.setStyleSheet(css)
        self.tema_atual = nome
        self.config.tema = nome

        if hasattr(self, "fundo"):
            self.fundo.definir_tema(nome)

        if hasattr(self, "miniplayer"):
            self.miniplayer.aplicar_tema(nome)

        if hasattr(self, "combo_tema"):
            self.combo_tema.blockSignals(True)
            self.combo_tema.setCurrentText(nome)
            self.combo_tema.blockSignals(False)

        self.nome_tela_atual = nome
        if hasattr(self, "stack"):
            self.stack.setCurrentWidget(self.telas[nome]["pagina"])
            # A tela que estava escondida pode estar desatualizada; recria
            # suas listas a partir do estado global antes de exibi-la.
            self._sincronizar_tela(nome)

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

        # O Hotline Miami não usa o painel lateral; ele tem um seletor
        # compacto no topo que precisa acompanhar as mesmas playlists.
        combo = tela.get("combo_playlist")
        if combo is not None:
            combo.blockSignals(True)
            combo.clear()
            combo.addItem("Selecione uma playlist", "")
            primeiro_item = combo.model().item(0)
            if primeiro_item is not None:
                primeiro_item.setEnabled(False)
            for pasta in self.config.pastas_musicas:
                caminho = Path(pasta)
                nome = caminho.name or str(caminho)
                combo.addItem(self._texto_visor(tela, nome), pasta)
            indice = combo.findData(self.playlist_selecionada)
            combo.setCurrentIndex(indice if indice >= 0 else 0)
            combo.blockSignals(False)

        self._selecionar_playlist_na_lista(tela, self.playlist_selecionada)

    def _selecionar_playlist_na_lista(
        self,
        tela: dict,
        pasta: str | None,
    ) -> None:
        """Marca visualmente a playlist selecionada no painel esquerdo."""
        lista = tela["lista_playlists"]

        combo = tela.get("combo_playlist")
        if combo is not None:
            indice = combo.findData(pasta) if pasta else 0
            combo.blockSignals(True)
            combo.setCurrentIndex(indice if indice >= 0 else 0)
            combo.blockSignals(False)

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

    def _selecionar_playlist_combo(self, combo: QComboBox) -> None:
        """Seletor compacto do Hotline Miami: troca a playlist atual."""
        pasta = combo.currentData()
        if pasta and pasta != self.playlist_selecionada:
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
                f"Reprodução indisponível: {self.player.motivo}. Detalhes em lily.log."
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
                _capa_quadrada(capa, tela["capa"].width())
            )
        else:
            tela["capa"].setText("LILY")

        if hasattr(self, "miniplayer"):
            self.miniplayer.definir_musica(arquivo.stem, capa)

    def _alternar_reproducao(self) -> None:
        if not self.player.disponivel:
            self.statusBar().showMessage(
                f"Reprodução indisponível: {self.player.motivo}. Detalhes em lily.log."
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

        # Todas as telas compartilham o mesmo estado; zera as sete barras.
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
        if nome_tela in {"Neon Synth", "Matrix", "Red Blood"}:
            return "[ PAUSE ]" if tocando else "[ PLAY ]"
        if nome_tela in {"Hotline Miami", "LCD"}:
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
                f"Reprodução indisponível: {self.player.motivo}. Detalhes em lily.log."
            )

    def closeEvent(self, event) -> None:
        """Salva as preferências e encerra o VLC ao fechar a janela."""
        if hasattr(self, "miniplayer"):
            self.miniplayer.close()
        self.config.salvar()
        self.player.parar()
        super().closeEvent(event)
