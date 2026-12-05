"""
Motor de reprodução da Lily.

Este módulo cuida exclusivamente do VLC (tocar, pausar, parar, carregar
arquivos, volume e posição) e da extração de capas com mutagen.
Nenhuma parte da interface deve ser criada aqui.
"""

import ctypes
import os
import sys
from pathlib import Path

from PyQt6.QtCore import QObject, pyqtSignal
from PyQt6.QtGui import QPixmap


def _adicionar_ao_ld_library_path(diretorio: Path) -> None:
    """Inclui um diretório no LD_LIBRARY_PATH sem duplicar entradas."""
    atual = os.environ.get("LD_LIBRARY_PATH", "")
    partes = [parte for parte in atual.split(os.pathsep) if parte]
    caminho = str(diretorio)
    if caminho not in partes:
        os.environ["LD_LIBRARY_PATH"] = os.pathsep.join([caminho, *partes])


def _adicionar_ao_path(diretorio: Path) -> None:
    """Inclui um diretório no PATH sem duplicar entradas."""
    atual = os.environ.get("PATH", "")
    partes = [parte for parte in atual.split(os.pathsep) if parte]
    caminho = str(diretorio)
    if caminho not in partes:
        os.environ["PATH"] = os.pathsep.join([caminho, *partes])


def _primeira_biblioteca(diretorio: Path, padrao: str) -> Path | None:
    """Retorna a primeira biblioteca que corresponde ao padrão informado."""
    candidatos = sorted(
        caminho
        for caminho in diretorio.glob(padrao)
        if caminho.is_file() or caminho.is_symlink()
    )
    return candidatos[0] if candidatos else None


def _configurar_vlc_windows_embutido(base: Path) -> None:
    """Configura o python-vlc para usar as DLLs extraídas pelo onefile.

    Os plugins PRECISAM ficar em ``plugins`` ao lado da libvlc.dll: é lá
    que o VLC procura sozinho. A variável VLC_PLUGIN_PATH definida pelo
    Python não chega à libvlc no Windows (ela lê o ambiente por outra
    cópia do runtime C), então não dá para depender dela.
    """
    diretorio_plugins = base / "plugins"
    if not diretorio_plugins.is_dir():
        diretorio_plugins = base / "vlc" / "plugins"  # builds antigos
    dll_vlc = base / "libvlc.dll"
    dll_core = base / "libvlccore.dll"

    _adicionar_ao_path(base)

    # No Windows atual, add_dll_directory é a forma correta de permitir
    # que libvlc.dll encontre libvlccore.dll e as demais dependências.
    if hasattr(os, "add_dll_directory"):
        try:
            os.add_dll_directory(str(base))
        except OSError as erro:
            print(
                "[Lily] Aviso: não foi possível registrar o diretório "
                f"das DLLs do VLC: {erro}"
            )

    if diretorio_plugins.is_dir():
        os.environ["VLC_PLUGIN_PATH"] = str(diretorio_plugins)
        os.environ["PYTHON_VLC_MODULE_PATH"] = str(diretorio_plugins)

    if dll_vlc.is_file():
        os.environ["PYTHON_VLC_LIB_PATH"] = str(dll_vlc)

    if dll_core.is_file():
        try:
            # Pré-carrega o core antes da libvlc no executável onefile.
            ctypes.WinDLL(str(dll_core))
        except (AttributeError, OSError) as erro:
            print(
                "[Lily] Aviso: não foi possível pré-carregar "
                f"libvlccore.dll: {erro}"
            )


def _configurar_vlc_embutido() -> None:
    """Aponta o python-vlc para as bibliotecas embutidas no pacote.

    No Windows, o PyInstaller extrai o executável onefile em
    ``sys._MEIPASS``; as DLLs e a pasta de plugins do VLC ficam lá.
    No Linux/AppImage, os arquivos ficam em ``APPDIR/usr/lib``.
    Fora desses ambientes, nada é alterado.
    """
    if (
        sys.platform == "win32"
        and getattr(sys, "frozen", False)
        and hasattr(sys, "_MEIPASS")
    ):
        _configurar_vlc_windows_embutido(Path(sys._MEIPASS))
        return

    appdir = os.environ.get("APPDIR")
    if not appdir:
        return

    diretorio_lib = Path(appdir) / "usr" / "lib"
    diretorio_plugins = diretorio_lib / "vlc" / "plugins"
    if not diretorio_lib.is_dir():
        return

    _adicionar_ao_ld_library_path(diretorio_lib)

    if diretorio_plugins.is_dir():
        os.environ["VLC_PLUGIN_PATH"] = str(diretorio_plugins)
        os.environ["PYTHON_VLC_MODULE_PATH"] = str(diretorio_plugins)

    biblioteca_vlc = _primeira_biblioteca(diretorio_lib, "libvlc.so*")
    biblioteca_core = _primeira_biblioteca(diretorio_lib, "libvlccore.so*")

    if biblioteca_vlc is not None:
        os.environ["PYTHON_VLC_LIB_PATH"] = str(biblioteca_vlc)

    if biblioteca_core is not None:
        try:
            # Carrega o core antes da libvlc para que a dependência seja
            # resolvida mesmo se o processo não tiver herdado o AppRun.
            ctypes.CDLL(str(biblioteca_core), mode=ctypes.RTLD_GLOBAL)
        except OSError as erro:
            print(
                "[Lily] Aviso: não foi possível pré-carregar "
                f"libvlccore: {erro}"
            )


_configurar_vlc_embutido()

# ---------------------------------------------------------------------------
# Dependências opcionais: se o VLC ou o mutagen não estiverem instalados,
# a janela ainda abre e o restante da interface continua funcionando.
# ---------------------------------------------------------------------------
ERRO_IMPORTACAO_VLC: str | None = None
try:
    import vlc
except (ImportError, OSError) as _erro:  # pragma: no cover - depende do ambiente
    vlc = None
    ERRO_IMPORTACAO_VLC = f"{type(_erro).__name__}: {_erro}"
except (Exception, SystemExit) as _erro:  # noqa: BLE001 - python-vlc chama sys.exit se a DLL falhar
    vlc = None
    ERRO_IMPORTACAO_VLC = f"{type(_erro).__name__}: {_erro}"


def _pasta_log() -> Path:
    if sys.platform == "win32":
        base = os.environ.get("APPDATA") or Path.home() / "AppData" / "Roaming"
        return Path(base) / "Lily"
    base = os.environ.get("XDG_CONFIG_HOME") or Path.home() / ".config"
    return Path(base) / "lily"


def relatorio_vlc() -> dict:
    """Informações para descobrir por que o VLC não iniciou."""
    base = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
    plugins = base / "plugins"
    info = {
        "plataforma": sys.platform,
        "empacotado": bool(getattr(sys, "frozen", False)),
        "pasta_base": str(base),
        "libvlc.dll": (base / "libvlc.dll").is_file(),
        "libvlccore.dll": (base / "libvlccore.dll").is_file(),
        "pasta_plugins": str(plugins),
        "plugins_encontrados": sum(1 for _ in plugins.rglob("*.dll")) if plugins.is_dir() else 0,
        "erro_importacao": ERRO_IMPORTACAO_VLC,
        "VLC_PLUGIN_PATH": os.environ.get("VLC_PLUGIN_PATH"),
        "PYTHON_VLC_LIB_PATH": os.environ.get("PYTHON_VLC_LIB_PATH"),
    }
    if vlc is not None:
        try:
            info["versao_vlc"] = vlc.libvlc_get_version().decode(errors="replace")
        except Exception as erro:  # noqa: BLE001
            info["versao_vlc"] = f"erro: {erro}"
    return info


def gravar_log_vlc(motivo: str) -> Path | None:
    """Grava o motivo e o relatório em lily.log (pasta de configuração)."""
    try:
        pasta = _pasta_log()
        pasta.mkdir(parents=True, exist_ok=True)
        caminho = pasta / "lily.log"
        linhas = [f"Motivo: {motivo}"] + [f"{k}: {v}" for k, v in relatorio_vlc().items()]
        caminho.write_text("\n".join(linhas) + "\n", encoding="utf-8")
        return caminho
    except OSError:
        return None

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
        self.motivo = ""  # por que a reprodução está indisponível (para a interface)
        self.instancia = None
        self.player = None
        self._media = None
        self.arquivo_atual: str | None = None
        self._volume = 70

        if not self.disponivel:
            self.motivo = "o VLC embutido não carregou"
            gravar_log_vlc(f"{self.motivo} ({ERRO_IMPORTACAO_VLC})")
            return

        # "--no-video" evita janelas de vídeo; "--quiet" reduz o log do VLC.
        try:
            self.instancia = vlc.Instance("--no-video", "--quiet")
        except Exception:  # noqa: BLE001
            self.instancia = None
        if self.instancia is None:
            self.disponivel = False
            self.motivo = "o VLC não conseguiu iniciar (plugins não encontrados)"
            gravar_log_vlc(self.motivo)
            return

        self.player = self.instancia.media_player_new()
        if self.player is None:
            self.disponivel = False
            self.motivo = "o VLC não conseguiu criar o player"
            gravar_log_vlc(self.motivo)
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
