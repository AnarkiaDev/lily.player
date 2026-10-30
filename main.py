"""
Lily - Player de música
Ponto de entrada da aplicação.

Este arquivo deve permanecer enxuto: apenas inicia o Qt, cria a janela
principal e entrega o controle para o loop de eventos.
"""

import sys

from PyQt6.QtWidgets import QApplication

from interface import JanelaPrincipal


def main() -> int:
    """Cria a aplicação, mostra a janela principal e executa o loop do Qt."""
    app = QApplication(sys.argv)
    app.setApplicationName("Lily")
    app.setOrganizationName("Lily")

    janela = JanelaPrincipal()
    janela.show()

    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
