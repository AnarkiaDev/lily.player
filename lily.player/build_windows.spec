# -*- mode: python ; coding: utf-8 -*-
"""
Build Windows da Lily (PyInstaller --onefile).

Uso:
    pyinstaller build_windows.spec

O PyInstaller deve ser executado no Windows, onde o VLC precisa estar
instalado para que as DLLs e os plugins sejam copiados para dentro do .exe.
Também é possível apontar a instalação manualmente:

    set VLC_DIR=C:\\Program Files\\VideoLAN\\VLC
    pyinstaller build_windows.spec
"""

import os
import shutil
from pathlib import Path

from PyInstaller.utils.hooks import collect_all

PROJECT_DIR = (
    Path(SPECPATH).resolve()
    if "SPECPATH" in globals()
    else Path.cwd().resolve()
)

# ---------------------------------------------------------------------------
# Localiza o VLC instalado no Windows.
# ---------------------------------------------------------------------------
def localizar_vlc() -> Path:
    candidatos: list[Path] = []

    if os.environ.get("VLC_DIR"):
        candidatos.append(Path(os.environ["VLC_DIR"]).expanduser())

    vlc_exe = shutil.which("vlc")
    if vlc_exe:
        candidatos.append(Path(vlc_exe).resolve().parent)

    program_files = os.environ.get("ProgramFiles", r"C:\Program Files")
    program_files_x86 = os.environ.get(
        "ProgramFiles(x86)", r"C:\Program Files (x86)"
    )
    candidatos.extend(
        [
            Path(program_files) / "VideoLAN" / "VLC",
            Path(program_files_x86) / "VideoLAN" / "VLC",
            Path(r"C:\Program Files\VideoLAN\VLC"),
            Path(r"C:\Program Files (x86)\VideoLAN\VLC"),
        ]
    )

    vistos: set[Path] = set()
    for candidato in candidatos:
        try:
            candidato = candidato.resolve()
        except OSError:
            continue
        if candidato in vistos:
            continue
        vistos.add(candidato)

        if (
            (candidato / "libvlc.dll").is_file()
            and (candidato / "libvlccore.dll").is_file()
            and (candidato / "plugins").is_dir()
        ):
            return candidato

    raise SystemExit(
        "VLC não encontrado. Instale o VLC no Windows ou defina a "
        "variável de ambiente VLC_DIR apontando para a pasta do VLC."
    )


VLC_DIR = localizar_vlc()
VLC_PLUGINS_DIR = VLC_DIR / "plugins"

print(f"[build_windows] VLC encontrado em: {VLC_DIR}")

# ---------------------------------------------------------------------------
# PyQt6 e python-vlc.
# ---------------------------------------------------------------------------
pyqt_datas, pyqt_binaries, pyqt_hiddenimports = collect_all("PyQt6")
vlc_datas, vlc_binaries, vlc_hiddenimports = collect_all("vlc")

datas = list(pyqt_datas) + list(vlc_datas)
binaries = list(pyqt_binaries) + list(vlc_binaries)
hiddenimports = list(pyqt_hiddenimports) + list(vlc_hiddenimports)

# Garante que todos os módulos .py locais entrem no executável.
hiddenimports += sorted(
    arquivo.stem
    for arquivo in PROJECT_DIR.glob("*.py")
    if arquivo.name != "main.py"
)

# ---------------------------------------------------------------------------
# DLLs do VLC na raiz do executável onefile.
# ---------------------------------------------------------------------------
for dll in ("libvlc.dll", "libvlccore.dll"):
    caminho_dll = VLC_DIR / dll
    if not caminho_dll.is_file():
        raise SystemExit(f"DLL obrigatória do VLC não encontrada: {caminho_dll}")
    binaries.append((str(caminho_dll), "."))

# Copia a árvore inteira de plugins para _MEIPASS/plugins, ao lado da
# libvlc.dll: é onde o VLC procura sozinho no Windows. (Em _MEIPASS/vlc/plugins
# ele não achava, e o Player abria sem conseguir tocar.)
for arquivo in VLC_PLUGINS_DIR.rglob("*"):
    if not arquivo.is_file():
        continue
    relativo = arquivo.relative_to(VLC_PLUGINS_DIR)
    destino = Path("plugins") / relativo.parent
    datas.append((str(arquivo), str(destino)))

# ---------------------------------------------------------------------------
# Fontes embarcadas (ex.: GoodLookingFont, usada pelo tema Y2K). Vão para
# _MEIPASS/fonts, de onde main.py as carrega via QFontDatabase.
# ---------------------------------------------------------------------------
FONTS_DIR = PROJECT_DIR / "fonts"
if FONTS_DIR.is_dir():
    for arquivo in FONTS_DIR.iterdir():
        if arquivo.is_file() and arquivo.suffix.lower() in (".ttf", ".otf"):
            datas.append((str(arquivo), "fonts"))
            print(f"[build_windows] Fonte embarcada: {arquivo.name}")

# ---------------------------------------------------------------------------
# Ícone: o .ico vai no executável; o .svg/.png vão para _MEIPASS/icones,
# de onde main.py define o ícone das janelas.
# ---------------------------------------------------------------------------
ICONES_DIR = PROJECT_DIR / "icones"
for nome in ("lily.svg", "lily.png"):
    if (ICONES_DIR / nome).is_file():
        datas.append((str(ICONES_DIR / nome), "icones"))

# ---------------------------------------------------------------------------
# Análise e executável único.
# ---------------------------------------------------------------------------
a = Analysis(
    [str(PROJECT_DIR / "main.py")],
    pathex=[str(PROJECT_DIR)],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)

pyz = PYZ(a.pure)

opcoes_exe = {
    "name": "Lily",
    "debug": False,
    "bootloader_ignore_signals": False,
    "strip": False,
    "upx": False,
    "upx_exclude": [],
    "runtime_tmpdir": None,
    "console": False,
    "disable_windowed_traceback": False,
    "argv_emulation": False,
    "target_arch": None,
    "codesign_identity": None,
    "entitlements_file": None,
}

icone = ICONES_DIR / "lily.ico"
if icone.is_file():
    opcoes_exe["icon"] = str(icone)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    **opcoes_exe,
)
