"""
Motor de reprodução da Lily.

Este módulo cuida exclusivamente do VLC (tocar, pausar, parar, carregar
arquivos, volume e posição) e da extração de capas com mutagen.
Nenhuma parte da interface deve ser criada aqui.
"""

from pathlib import Path

from PyQt6.QtCore import QObject, pyqtSignal
from PyQt6.QtGui import QPixmap

# ---------------------------------------------------------------------------
# Dependências opcionais: se o VLC ou o mutagen não estiverem instalados,
# a janela ainda abre e o restante da interface continua funcionando.
# ---------------------------------------------------------------------------
try:
    import vlc
except ImportError:  # pragma: no cover - depende do ambiente do usuário
    vlc = None

try:
    from mutagen import File as MutagenFile
    from mutagen.flac import FLAC, Picture
    from mutagen.id3 import APIC
    from mutagen.mp3 import MP3
    from mutagen.mp4 import MP4
    from mutagen.oggvorbis import OggVorbis

    MUTAGEN_DISPONIVEL = True
except ImportError:  # pragma: no cover - depende do ambiente do usuário
    MutagenFile = None
    MUTAGEN_DISPONIVEL = False


class PlayerVLC(QObject):
    """Encapsula o MediaPlayer do python-vlc e expõe uma API simples."""

    # Sinais para a interface reagir sem conhecer detalhes do VLC.
    musica_carregada = pyqtSignal(str)
    estado_alterado = pyqtSignal(bool)
    fim_musica = pyqtSignal()

    def __init__(self, parent: QObject | None = None):
        super().__init__(parent)

        self.disponivel = vlc is not None
        self.instancia = None
        self.player = None
        self._media = None
        self.arquivo_atual: str | None = None
        self._volume = 70

        if not self.disponivel:
            return

        # "--no-video" evita janelas de vídeo; "--quiet" reduz o log do VLC.
        self.instancia = vlc.Instance("--no-video", "--quiet")
        if self.instancia is None:
            self.disponivel = False
            return

        self.player = self.instancia.media_player_new()
        if self.player is None:
            self.disponivel = False
            return

        self.player.audio_set_volume(self._volume)
        self.player.event_manager().event_attach(
            vlc.EventType.MediaPlayerEndReached, self._ao_terminar
        )

    # ------------------------------------------------------------------
    # Carregamento e controles de reprodução
    # ------------------------------------------------------------------
    def carregar(self, caminho: str | Path) -> bool:
        """Prepara um arquivo no VLC sem iniciar a reprodução."""
        if not self.disponivel or not self.player:
            return False

        arquivo = Path(caminho).expanduser()
        if not arquivo.is_file():
            print(f"[Lily] Arquivo não encontrado: {arquivo}")
            return False

        self._media = self.instancia.media_new(str(arquivo))
        self.player.set_media(self._media)
        self.arquivo_atual = str(arquivo)
        self.musica_carregada.emit(self.arquivo_atual)
        return True

    def tocar(self, caminho: str | Path | None = None) -> bool:
        """Toca o arquivo informado ou retoma a música já carregada."""
        if not self.disponivel or not self.player:
            return False

        if caminho is not None and not self.carregar(caminho):
            return False

        if not self.arquivo_atual:
            return False

        self.player.play()
        self.estado_alterado.emit(True)
        return True

    def pausar(self) -> None:
        """Pausa a reprodução atual."""
        if self.disponivel and self.player and self.esta_tocando():
            self.player.pause()
            self.estado_alterado.emit(False)

    def retomar(self) -> None:
        """Retoma a música pausada."""
        if self.disponivel and self.player and self.arquivo_atual:
            self.player.play()
            self.estado_alterado.emit(True)

    def alternar_pausa(self) -> None:
        """Alterna entre tocar e pausar."""
        if self.esta_tocando():
            self.pausar()
        else:
            self.retomar()

    def parar(self) -> None:
        """Para a reprodução e volta ao início."""
        if self.disponivel and self.player:
            self.player.stop()
            self.estado_alterado.emit(False)

    def esta_tocando(self) -> bool:
        """Indica se o VLC está reproduzindo algo neste momento."""
        if not self.disponivel or not self.player:
            return False
        return self.player.is_playing() == 1

    # ------------------------------------------------------------------
    # Volume, posição e duração
    # ------------------------------------------------------------------
    def definir_volume(self, volume: int) -> None:
        """Ajusta o volume entre 0 e 100."""
        self._volume = max(0, min(100, int(volume)))
        if self.disponivel and self.player:
            self.player.audio_set_volume(self._volume)

    @property
    def volume(self) -> int:
        return self._volume

    def posicao(self) -> int:
        """Posição atual em milissegundos."""
        if not self.disponivel or not self.player:
            return 0
        return max(0, self.player.get_time())

    def duracao(self) -> int:
        """Duração total em milissegundos (0 enquanto desconhecida)."""
        if not self.disponivel or not self.player:
            return 0
        return max(0, self.player.get_length())

    def definir_posicao(self, fracao: float) -> None:
        """Busca uma posição relativa (0.0 a 1.0) na música."""
        if not self.disponivel or not self.player:
            return
        self.player.set_position(max(0.0, min(1.0, float(fracao))))

    # ------------------------------------------------------------------
    # Capa
    # ------------------------------------------------------------------
    @staticmethod
    def extrair_capa(caminho: str | Path) -> QPixmap | None:
        """Extrai a capa embutida no arquivo usando mutagen.

        Retorna um QPixmap pronto para a interface ou None se não houver capa.
        """
        if not caminho or not MUTAGEN_DISPONIVEL:
            return None

        try:
            audio = MutagenFile(str(caminho))
            if audio is None:
                return None

            dados = None

            # MP3: a capa fica em um frame APIC dentro das tags ID3.
            if isinstance(audio, MP3) and audio.tags:
                for tag in audio.tags.values():
                    if isinstance(tag, APIC):
                        dados = tag.data
                        break

            # FLAC: lista de imagens anexadas.
            elif isinstance(audio, FLAC):
                if audio.pictures:
                    dados = audio.pictures[0].data

            # M4A/MP4: capa na chave "covr".
            elif isinstance(audio, MP4):
                capas = audio.tags.get("covr") if audio.tags else None
                if capas:
                    dados = bytes(capas[0])

            # OGG: capa codificada em base64 em metadata_block_picture.
            elif isinstance(audio, OggVorbis):
                import base64

                blocos = audio.get("metadata_block_picture", [])
                if blocos:
                    dados = Picture(base64.b64decode(blocos[0])).data

            if not dados:
                return None

            pixmap = QPixmap()
            if pixmap.loadFromData(dados):
                return pixmap
        except Exception as erro:  # arquivo corrompido ou tag inesperada
            print(f"[Lily] Não foi possível extrair a capa: {erro}")

        return None

    # ------------------------------------------------------------------
    # Callback interno do VLC
    # ------------------------------------------------------------------
    def _ao_terminar(self, _evento=None) -> None:
        """Avisa a interface quando a música chega ao fim."""
        self.fim_musica.emit()
