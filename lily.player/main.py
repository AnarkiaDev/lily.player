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


def _diagnostico(saida: str) -> int:
    """Testa o VLC embutido sem abrir a janela e grava o resultado em JSON.

    Usado pelo GitHub Actions (numa máquina SEM VLC instalado) para provar
    que o .exe toca sozinho. Gera um som curto (.wav) e toca numa saída de
    áudio falsa, então funciona mesmo sem caixa de som.
    """
    import json
    import struct
    import tempfile
    import time
    import wave

    import player_vlc

    resultado = player_vlc.relatorio_vlc()
    player = player_vlc.PlayerVLC()
    resultado["disponivel"] = player.disponivel
    resultado["motivo"] = player.motivo
    resultado["tocou"] = False

    if player.disponivel:
        som = os.path.join(tempfile.gettempdir(), "lily-diagnostico.wav")
        with wave.open(som, "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(22050)
            w.writeframes(b"".join(struct.pack("<h", (i % 50) * 400) for i in range(22050 * 2)))
        vlc = player_vlc.vlc
        inst = vlc.Instance("--no-video", "--quiet", "--aout=dummy")
        mp = inst.media_player_new()
        mp.set_media(inst.media_new(som))
        mp.play()
        estados = []
        for _ in range(40):
            time.sleep(0.1)
            estado = str(mp.get_state())
            if not estados or estados[-1] != estado:
                estados.append(estado)
            if mp.get_time() > 300:
                resultado["tocou"] = True
                break
        resultado["estados"] = estados
        mp.stop()

    with open(saida, "w", encoding="utf-8") as arquivo:
        json.dump(resultado, arquivo, ensure_ascii=False, indent=2)
    return 0 if resultado["tocou"] else 1


def main() -> int:
    """Cria a aplicação, mostra a janela principal e executa o loop do Qt."""
    if len(sys.argv) >= 3 and sys.argv[1] == "--diagnostico":
        return _diagnostico(sys.argv[2])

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
