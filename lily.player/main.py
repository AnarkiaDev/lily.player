"""
Lily - Player de música
Ponto de entrada da aplicação.

Este arquivo deve permanecer enxuto: apenas inicia o Qt, cria a janela
principal e entrega o controle para o loop de eventos.
"""

import os
import sys

from PyQt6.QtGui import QFontDatabase
from PyQt6.QtWidgets import QApplication

from interface import JanelaPrincipal


def _carregar_fontes() -> None:
    """Registra as fontes embarcadas (pasta ``fonts/``) na aplicação.

    Resolve o caminho tanto rodando do código quanto empacotado pelo
    PyInstaller (``sys._MEIPASS``), para que os temas possam referenciar as
    famílias pelo nome na folha de estilo.
    """
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    pasta = os.path.join(base, "fonts")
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

    janela = JanelaPrincipal()
    janela.show()

    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
