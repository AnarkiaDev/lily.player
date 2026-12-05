"""
Lily - Player de música
Ponto de entrada da aplicação.

Este arquivo deve permanecer enxuto: apenas inicia o Qt, cria a janela
principal e entrega o controle para o loop de eventos.
"""

import os
import sys

from PyQt6.QtGui import QFontDatabase, QIcon
from PyQt6.QtWidgets import QApplication

from interface import JanelaPrincipal


def _pasta_base() -> str:
    """Pasta dos recursos: a do código ou a do PyInstaller (``_MEIPASS``)."""
    return getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))


def _carregar_icone(app: QApplication) -> None:
    """Ícone do app (nota musical que floresce num lírio) em todas as janelas."""
    pasta = os.path.join(_pasta_base(), "icones")
    icone = QIcon()
    for nome in ("lily.svg", "lily.png"):
        caminho = os.path.join(pasta, nome)
        if os.path.isfile(caminho):
            icone.addFile(caminho)
    if not icone.isNull():
        app.setWindowIcon(icone)


def _carregar_fontes() -> None:
    """Registra as fontes embarcadas (pasta ``fonts/``) na aplicação.

    Resolve o caminho tanto rodando do código quanto empacotado pelo
    PyInstaller (``sys._MEIPASS``), para que os temas possam referenciar as
    famílias pelo nome na folha de estilo.
    """
    pasta = os.path.join(_pasta_base(), "fonts")
    if not os.path.isdir(pasta):
        return
    for nome in sorted(os.listdir(pasta)):
        if nome.lower().endswith((".ttf", ".otf")):
            QFontDatabase.addApplicationFont(os.path.join(pasta, nome))


def main() -> int:
    """Cria a aplicação, mostra a janela principal e executa o loop do Qt."""
    app = QApplication(sys.argv)
    app.setApplicationName("Lily")
    app.setOrganizationName("Lily")
    _carregar_fontes()
    _carregar_icone(app)

    janela = JanelaPrincipal()
    janela.show()

    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
