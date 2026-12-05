#!/usr/bin/env bash
# ---------------------------------------------------------------------------
# Gera o AppImage da Lily com Python, PyQt6 e VLC embutidos.
#
# O AppImage final não depende do VLC instalado no sistema: a libvlc,
# a libvlccore e todos os plugins são copiados para dentro do AppDir.
#
# Variáveis opcionais:
#   VLC_LIB_DIR       diretório onde estão libvlc.so* e libvlccore.so*
#   VLC_PLUGINS_DIR   diretório de plugins do VLC
#   APPIMAGETOOL      caminho do appimagetool
#   PYTHON_BIN        interpretador usado para montar o pacote
#   VERSION           versão exibida no nome do AppImage (padrão: 1.0.0)
# ---------------------------------------------------------------------------
set -euo pipefail

PROJECT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
APP_NAME="${APP_NAME:-Lily}"
APP_ID="${APP_ID:-io.github.lilyplayer}"
VERSION="${VERSION:-1.0.0}"
ARCH="${ARCH:-$(uname -m)}"
BUILD_DIR="${BUILD_DIR:-$PROJECT_DIR/build}"
APPDIR="${APPDIR:-$BUILD_DIR/AppDir}"
DIST_DIR="${DIST_DIR:-$PROJECT_DIR/dist}"
PYTHON_BIN="${PYTHON_BIN:-python3}"
APPIMAGETOOL="${APPIMAGETOOL:-appimagetool}"
VENV_DIR="$BUILD_DIR/venv"

log() {
    printf '[build] %s\n' "$*"
}

die() {
    printf '[build] ERRO: %s\n' "$*" >&2
    exit 1
}

if [[ -z "$APPDIR" || "$APPDIR" == "/" ]]; then
    die "APPDIR inválido: '$APPDIR'"
fi

command -v "$PYTHON_BIN" >/dev/null 2>&1 \
    || die "Python não encontrado: $PYTHON_BIN"
command -v "$APPIMAGETOOL" >/dev/null 2>&1 \
    || die "appimagetool não encontrado: $APPIMAGETOOL"

# ---------------------------------------------------------------------------
# 1. Prepara um ambiente isolado com PyInstaller e as dependências da Lily.
# ---------------------------------------------------------------------------
log "Preparando ambiente de build..."
mkdir -p "$BUILD_DIR"

if [[ ! -x "$VENV_DIR/bin/pyinstaller" ]]; then
    "$PYTHON_BIN" -m venv --system-site-packages "$VENV_DIR"
    "$VENV_DIR/bin/python" -m pip install --upgrade pip
    "$VENV_DIR/bin/python" -m pip install --upgrade pyinstaller
fi

if ! "$VENV_DIR/bin/python" -c 'import PyQt6, vlc, mutagen' \
        >/dev/null 2>&1; then
    log "Instalando PyQt6, python-vlc e mutagen no ambiente de build..."
    "$VENV_DIR/bin/python" -m pip install --upgrade PyQt6 python-vlc mutagen
fi

# ---------------------------------------------------------------------------
# 2. Empacota o Python, o PyQt6 e o código da Lily em usr/bin/lily.
# ---------------------------------------------------------------------------
log "Empacotando a aplicação com PyInstaller..."
rm -rf \
    "$APPDIR" \
    "$BUILD_DIR/pyinstaller-dist" \
    "$BUILD_DIR/pyinstaller-build" \
    "$BUILD_DIR/$APP_NAME.spec"

"$VENV_DIR/bin/pyinstaller" \
    --noconfirm \
    --clean \
    --windowed \
    --onedir \
    --name "$APP_NAME" \
    --distpath "$BUILD_DIR/pyinstaller-dist" \
    --workpath "$BUILD_DIR/pyinstaller-build" \
    --specpath "$BUILD_DIR" \
    --paths "$PROJECT_DIR" \
    "$PROJECT_DIR/main.py"

mkdir -p "$APPDIR/usr/bin/lily" "$APPDIR/usr/lib"
cp -a "$BUILD_DIR/pyinstaller-dist/$APP_NAME/." "$APPDIR/usr/bin/lily/"

# ---------------------------------------------------------------------------
# 3. Copia libvlc.so* e libvlccore.so* para usr/lib/.
# ---------------------------------------------------------------------------
VLC_LIB_DIRS=()
if [[ -n "${VLC_LIB_DIR:-}" ]]; then
    VLC_LIB_DIRS+=("$VLC_LIB_DIR")
fi
VLC_LIB_DIRS+=(
    /usr/lib/x86_64-linux-gnu
    /lib/x86_64-linux-gnu
    /usr/lib64
    /lib64
    /usr/lib
    /lib
    /usr/local/lib
    /usr/local/lib64
)

copiar_biblioteca_vlc() {
    local padrao="$1"
    local destino="$2"
    local diretorio
    local arquivos
    local encontrados=()

    for diretorio in "${VLC_LIB_DIRS[@]}"; do
        [[ -d "$diretorio" ]] || continue
        shopt -s nullglob
        arquivos=("$diretorio"/$padrao)
        shopt -u nullglob
        if (( ${#arquivos[@]} > 0 )); then
            encontrados=("${arquivos[@]}")
            break
        fi
    done

    if (( ${#encontrados[@]} == 0 )); then
        return 1
    fi

    cp -a "${encontrados[@]}" "$destino/"
}

log "Copiando bibliotecas do VLC..."
copiar_biblioteca_vlc 'libvlc.so*' "$APPDIR/usr/lib" \
    || die "libvlc.so* não encontrada. Defina VLC_LIB_DIR."
copiar_biblioteca_vlc 'libvlccore.so*' "$APPDIR/usr/lib" \
    || die "libvlccore.so* não encontrada. Defina VLC_LIB_DIR."

# ---------------------------------------------------------------------------
# 4. Copia a pasta completa de plugins do VLC para usr/lib/vlc/plugins/.
# ---------------------------------------------------------------------------
VLC_PLUGINS_DIR="${VLC_PLUGINS_DIR:-}"
if [[ -z "$VLC_PLUGINS_DIR" ]]; then
    for diretorio in \
        /usr/lib/vlc/plugins \
        /usr/lib/x86_64-linux-gnu/vlc/plugins \
        /lib/x86_64-linux-gnu/vlc/plugins \
        /usr/lib64/vlc/plugins \
        /usr/local/lib/vlc/plugins; do
        if [[ -d "$diretorio" ]]; then
            VLC_PLUGINS_DIR="$diretorio"
            break
        fi
    done
fi

if [[ -z "$VLC_PLUGINS_DIR" ]]; then
    VLC_PLUGINS_DIR="$(
        find /usr/lib /lib /usr/local/lib \
            -type d -path '*/vlc/plugins' -print -quit 2>/dev/null \
            || true
    )"
fi

[[ -n "$VLC_PLUGINS_DIR" && -d "$VLC_PLUGINS_DIR" ]] \
    || die "Pasta de plugins do VLC não encontrada. Defina VLC_PLUGINS_DIR."

log "Copiando plugins de $VLC_PLUGINS_DIR..."
mkdir -p "$APPDIR/usr/lib/vlc/plugins"
cp -a "$VLC_PLUGINS_DIR/." "$APPDIR/usr/lib/vlc/plugins/"

# ---------------------------------------------------------------------------
# 5. Cria o AppRun com os caminhos do VLC embutido.
# ---------------------------------------------------------------------------
log "Criando AppRun..."
cat > "$APPDIR/AppRun" <<'APPRUN'
#!/usr/bin/env bash
set -e

APPDIR="$(cd -- "$(dirname -- "$(readlink -f -- "$0")")" && pwd)"
export APPDIR

# Bibliotecas embutidas (libvlc, libvlccore e demais dependências do AppDir).
export LD_LIBRARY_PATH="$APPDIR/usr/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
export VLC_PLUGIN_PATH="$APPDIR/usr/lib/vlc/plugins"
export PYTHON_VLC_MODULE_PATH="$VLC_PLUGIN_PATH"

# O python-vlc carrega explicitamente a libvlc embutida quando esta variável
# está definida, evitando que ele use uma instalação do sistema.
for biblioteca in "$APPDIR"/usr/lib/libvlc.so*; do
    if [ -e "$biblioteca" ]; then
        export PYTHON_VLC_LIB_PATH="$biblioteca"
        break
    fi
done

exec "$APPDIR/usr/bin/lily/@APP_NAME@" "$@"
APPRUN

sed -i "s|@APP_NAME@|$APP_NAME|g" "$APPDIR/AppRun"
chmod +x "$APPDIR/AppRun"

# ---------------------------------------------------------------------------
# 6. Metadados mínimos exigidos pelo appimagetool.
# ---------------------------------------------------------------------------
log "Criando arquivo .desktop e ícone..."
mkdir -p \
    "$APPDIR/usr/share/applications" \
    "$APPDIR/usr/share/icons/hicolor/scalable/apps"

cat > "$APPDIR/$APP_ID.desktop" <<EOF
[Desktop Entry]
Type=Application
Name=$APP_NAME
Comment=Player de música em Python, PyQt6 e VLC
Exec=$APP_NAME
Icon=lily
Terminal=false
Categories=AudioVideo;Audio;Player;
EOF

cp "$APPDIR/$APP_ID.desktop" \
    "$APPDIR/usr/share/applications/$APP_ID.desktop"

cat > "$APPDIR/lily.svg" <<'EOF'
<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256"
     viewBox="0 0 256 256">
  <rect width="256" height="256" rx="48" fill="#2B1B24"/>
  <circle cx="128" cy="128" r="74" fill="none" stroke="#FFB6C1"
          stroke-width="12"/>
  <path d="M112 88v80l64-40z" fill="#FFB6C1"/>
</svg>
EOF

cp "$APPDIR/lily.svg" \
    "$APPDIR/usr/share/icons/hicolor/scalable/apps/lily.svg"
ln -sfn lily.svg "$APPDIR/.DirIcon"

# ---------------------------------------------------------------------------
# 7. Gera o AppImage final.
# ---------------------------------------------------------------------------
log "Gerando AppImage..."
mkdir -p "$DIST_DIR"
SAIDA="$DIST_DIR/${APP_NAME}-${VERSION}-${ARCH}.AppImage"

ARCH="$ARCH" VERSION="$VERSION" \
    "$APPIMAGETOOL" "$APPDIR" "$SAIDA"

chmod +x "$SAIDA"
log "AppImage criado: $SAIDA"
