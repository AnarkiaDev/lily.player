"""
Interface gráfica da Lily.

Constrói a janela principal (QMainWindow), o cabeçalho com capa e
informações, os controles de reprodução, as abas Biblioteca e Fila e
aplica o tema salvo no config.json.

A lógica de reprodução fica em player_vlc.py e a de configuração em
config_manager.py; aqui apenas conectamos as duas coisas à interface.
"""

from pathlib import Path

from PyQt6.QtCore import Qt, QTimer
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


class JanelaPrincipal(QMainWindow):
    """Janela principal da Lily."""

    def __init__(self):
        super().__init__()

        # Estado da aplicação
        self.config = ConfigManager()
        self.player = PlayerVLC(self)
        self.arquivos_biblioteca: list[str] = []
        self.fila: list[str] = []
        self.indice_atual = -1

        # Atualiza barra de progresso e tempos a cada meio segundo.
        self._timer = QTimer(self)
        self._timer.setInterval(500)
        self._timer.timeout.connect(self._atualizar_progresso)

        self._montar_interface()
        self._conectar_sinais()
        self._aplicar_tema(self.config.tema)
        self._restaurar_estado()

    # ------------------------------------------------------------------
    # Montagem da interface
    # ------------------------------------------------------------------
    def _montar_interface(self) -> None:
        self.setWindowTitle("Lily")
        self.resize(980, 680)
        self.setMinimumSize(760, 540)

        central = QWidget()
        self.setCentralWidget(central)

        raiz = QVBoxLayout(central)
        raiz.setContentsMargins(16, 16, 16, 16)
        raiz.setSpacing(14)

        raiz.addWidget(self._criar_cabecalho())
        raiz.addWidget(self._criar_controles())

        self.abas = QTabWidget()
        self.abas.addTab(self._criar_aba_biblioteca(), "Biblioteca")
        self.abas.addTab(self._criar_aba_fila(), "Fila")
        raiz.addWidget(self.abas, 1)

        self.statusBar().showMessage("Pronto.")

    def _criar_cabecalho(self) -> QFrame:
        """Capa, título e artista da música atual."""
        painel = QFrame()
        painel.setObjectName("cabecalho")

        layout = QHBoxLayout(painel)
        layout.setContentsMargins(14, 14, 14, 14)
        layout.setSpacing(16)

        self.capa = QLabel("LILY")
        self.capa.setObjectName("capa")
        self.capa.setFixedSize(120, 120)
        self.capa.setAlignment(Qt.AlignmentFlag.AlignCenter)

        info = QVBoxLayout()
        info.setSpacing(6)

        self.titulo_musica = QLabel("Nenhuma música")
        self.titulo_musica.setObjectName("tituloMusica")
        self.titulo_musica.setWordWrap(True)

        self.artista_musica = QLabel("Adicione uma pasta para começar")
        self.artista_musica.setObjectName("artistaMusica")
        self.artista_musica.setWordWrap(True)

        info.addStretch()
        info.addWidget(self.titulo_musica)
        info.addWidget(self.artista_musica)
        info.addStretch()

        layout.addWidget(self.capa)
        layout.addLayout(info, 1)
        return painel

    def _criar_controles(self) -> QWidget:
        """Barra de progresso, botões de reprodução, volume e seletor de tema."""
        painel = QWidget()
        layout = QVBoxLayout(painel)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)

        # Linha da barra de progresso
        linha_tempo = QHBoxLayout()
        linha_tempo.setSpacing(10)

        self.tempo_atual = QLabel("0:00")
        self.tempo_atual.setObjectName("tempo")

        self.tempo_total = QLabel("0:00")
        self.tempo_total.setObjectName("tempo")
        self.tempo_total.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)

        self.barra_progresso = QSlider(Qt.Orientation.Horizontal)
        self.barra_progresso.setRange(0, 1000)

        linha_tempo.addWidget(self.tempo_atual)
        linha_tempo.addWidget(self.barra_progresso, 1)
        linha_tempo.addWidget(self.tempo_total)

        # Linha dos botões
        linha_botoes = QHBoxLayout()
        linha_botoes.setSpacing(8)

        self.botao_anterior = QPushButton("Anterior")
        self.botao_play = QPushButton("Tocar")
        self.botao_play.setObjectName("botaoPrincipal")
        self.botao_parar = QPushButton("Parar")
        self.botao_proxima = QPushButton("Próxima")
        self.botao_embaralhar = QPushButton("Embaralhar")

        linha_botoes.addWidget(self.botao_anterior)
        linha_botoes.addWidget(self.botao_play)
        linha_botoes.addWidget(self.botao_parar)
        linha_botoes.addWidget(self.botao_proxima)
        linha_botoes.addWidget(self.botao_embaralhar)
        linha_botoes.addStretch()

        # Volume
        rotulo_volume = QLabel("Volume")
        self.barra_volume = QSlider(Qt.Orientation.Horizontal)
        self.barra_volume.setRange(0, 100)
        self.barra_volume.setFixedWidth(120)

        linha_botoes.addWidget(rotulo_volume)
        linha_botoes.addWidget(self.barra_volume)

        # Seletor de tema
        rotulo_tema = QLabel("Tema")
        self.combo_tema = QComboBox()
        self.combo_tema.addItems(list(TEMAS.keys()))
        self.combo_tema.setFixedWidth(110)

        linha_botoes.addWidget(rotulo_tema)
        linha_botoes.addWidget(self.combo_tema)

        layout.addLayout(linha_tempo)
        layout.addLayout(linha_botoes)
        return painel

    def _criar_aba_biblioteca(self) -> QWidget:
        """Aba com todas as músicas encontradas nas pastas configuradas."""
        pagina = QWidget()
        layout = QVBoxLayout(pagina)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(10)

        barra = QHBoxLayout()
        self.rotulo_biblioteca = QLabel("Nenhuma pasta adicionada")
        self.rotulo_biblioteca.setObjectName("artistaMusica")

        self.botao_adicionar_pasta = QPushButton("Adicionar pasta")
        self.botao_adicionar_fila = QPushButton("Adicionar à fila")

        barra.addWidget(self.rotulo_biblioteca)
        barra.addStretch()
        barra.addWidget(self.botao_adicionar_pasta)
        barra.addWidget(self.botao_adicionar_fila)

        self.lista_biblioteca = QListWidget()
        self.lista_biblioteca.setToolTip("Clique duas vezes em uma música para tocar.")

        layout.addLayout(barra)
        layout.addWidget(self.lista_biblioteca, 1)
        return pagina

    def _criar_aba_fila(self) -> QWidget:
        """Aba com a fila de reprodução manual."""
        pagina = QWidget()
        layout = QVBoxLayout(pagina)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(10)

        barra = QHBoxLayout()
        self.rotulo_fila = QLabel("A fila está vazia")
        self.rotulo_fila.setObjectName("artistaMusica")

        self.botao_limpar_fila = QPushButton("Limpar fila")

        barra.addWidget(self.rotulo_fila)
        barra.addStretch()
        barra.addWidget(self.botao_limpar_fila)

        self.lista_fila = QListWidget()
        self.lista_fila.setToolTip("Clique duas vezes para tocar imediatamente.")

        layout.addLayout(barra)
        layout.addWidget(self.lista_fila, 1)
        return pagina

    # ------------------------------------------------------------------
    # Sinais
    # ------------------------------------------------------------------
    def _conectar_sinais(self) -> None:
        self.botao_anterior.clicked.connect(self._musica_anterior)
        self.botao_play.clicked.connect(self._alternar_reproducao)
        self.botao_parar.clicked.connect(self._parar)
        self.botao_proxima.clicked.connect(self._proxima_musica)
        self.botao_embaralhar.clicked.connect(self._embaralhar)

        self.botao_adicionar_pasta.clicked.connect(self._adicionar_pasta)
        self.botao_adicionar_fila.clicked.connect(self._adicionar_a_fila)
        self.botao_limpar_fila.clicked.connect(self._limpar_fila)

        self.lista_biblioteca.itemDoubleClicked.connect(self._tocar_item_biblioteca)
        self.lista_fila.itemDoubleClicked.connect(self._tocar_item_fila)

        self.barra_progresso.sliderReleased.connect(self._buscar_posicao)
        self.barra_volume.valueChanged.connect(self._mudar_volume)
        self.barra_volume.sliderReleased.connect(self.config.salvar)
        self.combo_tema.currentTextChanged.connect(self._mudar_tema)

        self.player.estado_alterado.connect(self._sincronizar_botao_play)
        self.player.fim_musica.connect(self._ao_fim_musica)

    # ------------------------------------------------------------------
    # Tema
    # ------------------------------------------------------------------
    def _aplicar_tema(self, nome: str) -> None:
        """Aplica o CSS do tema e mantém o seletor sincronizado."""
        nome = nome if nome in TEMAS else "Matrix"
        self.setStyleSheet(obter_tema(nome))
        self.config.tema = nome

        if hasattr(self, "combo_tema"):
            self.combo_tema.blockSignals(True)
            self.combo_tema.setCurrentText(nome)
            self.combo_tema.blockSignals(False)

    def _mudar_tema(self, nome: str) -> None:
        self._aplicar_tema(nome)
        self.config.salvar()
        self.statusBar().showMessage(f"Tema {nome} aplicado.")

    # ------------------------------------------------------------------
    # Biblioteca
    # ------------------------------------------------------------------
    def _carregar_biblioteca(self) -> None:
        """Varre as pastas configuradas e monta a lista de músicas."""
        encontrados: list[str] = []
        vistos: set[str] = set()

        for pasta in self.config.pastas_musicas:
            caminho_pasta = Path(pasta)
            if not caminho_pasta.is_dir():
                continue

            for arquivo in sorted(caminho_pasta.rglob("*")):
                if arquivo.suffix.lower() not in EXTENSOES_AUDIO:
                    continue

                caminho = str(arquivo)
                if caminho not in vistos:
                    vistos.add(caminho)
                    encontrados.append(caminho)

        self._preencher_lista(encontrados)
        self._atualizar_rotulo_biblioteca()

    def _preencher_lista(self, caminhos: list[str]) -> None:
        """Recria o QListWidget da biblioteca a partir de uma lista de caminhos."""
        self.lista_biblioteca.clear()

        for caminho in caminhos:
            item = QListWidgetItem(Path(caminho).stem)
            item.setData(Qt.ItemDataRole.UserRole, caminho)
            item.setToolTip(caminho)
            self.lista_biblioteca.addItem(item)

        self.arquivos_biblioteca = list(caminhos)
        self._sincronizar_indice()

    def _atualizar_rotulo_biblioteca(self) -> None:
        total = len(self.arquivos_biblioteca)
        pastas = len(self.config.pastas_musicas)
        if pastas == 0:
            self.rotulo_biblioteca.setText("Nenhuma pasta adicionada")
        else:
            self.rotulo_biblioteca.setText(
                f"{total} música(s) - {pastas} pasta(s)"
            )

    def _adicionar_pasta(self) -> None:
        pasta = QFileDialog.getExistingDirectory(
            self,
            "Escolher pasta de músicas",
            str(Path.home()),
        )
        if not pasta:
            return

        if self.config.adicionar_pasta(pasta):
            self._carregar_biblioteca()
            self.statusBar().showMessage("Pasta adicionada à biblioteca.")
        else:
            self.statusBar().showMessage("Essa pasta já está na biblioteca.")

    def _tocar_item_biblioteca(self, item: QListWidgetItem) -> None:
        caminho = item.data(Qt.ItemDataRole.UserRole)
        if caminho:
            self._tocar_arquivo(caminho)

    def _sincronizar_indice(self) -> None:
        """Descobre a posição da música atual dentro da biblioteca."""
        atual = self.player.arquivo_atual
        if atual and atual in self.arquivos_biblioteca:
            self.indice_atual = self.arquivos_biblioteca.index(atual)
        else:
            self.indice_atual = -1

    # ------------------------------------------------------------------
    # Reprodução
    # ------------------------------------------------------------------
    def _tocar_arquivo(self, caminho: str) -> None:
        if not self.player.disponivel:
            self.statusBar().showMessage("python-vlc não encontrado: reprodução indisponível.")
            return

        if not self.player.carregar(caminho):
            self.statusBar().showMessage("Não foi possível abrir essa música.")
            return

        self.player.tocar()
        self._atualizar_info(caminho)
        self._sincronizar_indice()

        self.config.ultima_musica = caminho
        self.config.salvar()

        self._timer.start()
        self.statusBar().showMessage(f"Tocando: {Path(caminho).stem}")

    def _atualizar_info(self, caminho: str) -> None:
        """Atualiza título, artista e capa da música carregada."""
        arquivo = Path(caminho)
        self.titulo_musica.setText(arquivo.stem)
        self.artista_musica.setText(arquivo.parent.name)

        self.capa.clear()
        capa = self.player.extrair_capa(caminho)
        if capa is not None and not capa.isNull():
            self.capa.setPixmap(
                capa.scaled(
                    self.capa.size(),
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation,
                )
            )
        else:
            self.capa.setText("LILY")

    def _alternar_reproducao(self) -> None:
        if not self.player.disponivel:
            self.statusBar().showMessage("python-vlc não encontrado: reprodução indisponível.")
            return

        if self.player.esta_tocando():
            self.player.pausar()
        elif self.player.arquivo_atual:
            self.player.retomar()
            self._timer.start()
        elif self.arquivos_biblioteca:
            self._tocar_arquivo(self.arquivos_biblioteca[0])
        else:
            self.statusBar().showMessage("Adicione uma pasta com músicas primeiro.")

    def _parar(self) -> None:
        self.player.parar()
        self._timer.stop()
        self.barra_progresso.setValue(0)
        self.tempo_atual.setText("0:00")
        self.tempo_total.setText("0:00")
        self.statusBar().showMessage("Reprodução parada.")

    def _proxima_musica(self) -> None:
        # A fila tem prioridade sobre a ordem da biblioteca.
        if self.fila:
            caminho = self.fila.pop(0)
            self._atualizar_lista_fila()
            self._tocar_arquivo(caminho)
            return

        if not self.arquivos_biblioteca:
            return

        if self.indice_atual < 0:
            proximo = 0
        else:
            proximo = (self.indice_atual + 1) % len(self.arquivos_biblioteca)

        self._tocar_arquivo(self.arquivos_biblioteca[proximo])

    def _musica_anterior(self) -> None:
        if not self.arquivos_biblioteca:
            return

        if self.indice_atual <= 0:
            anterior = len(self.arquivos_biblioteca) - 1
        else:
            anterior = self.indice_atual - 1

        self._tocar_arquivo(self.arquivos_biblioteca[anterior])

    def _ao_fim_musica(self) -> None:
        """Avança automaticamente; se for a única música, para."""
        if self.fila or len(self.arquivos_biblioteca) > 1:
            self._proxima_musica()
        else:
            self._parar()

    def _sincronizar_botao_play(self, tocando: bool) -> None:
        self.botao_play.setText("Pausar" if tocando else "Tocar")

    def _mudar_volume(self, valor: int) -> None:
        self.player.definir_volume(valor)
        self.config.volume = valor

    def _buscar_posicao(self) -> None:
        if self.player.duracao() > 0:
            self.player.definir_posicao(self.barra_progresso.value() / 1000.0)
            self._atualizar_progresso()

    def _atualizar_progresso(self) -> None:
        if not self.player.disponivel or not self.player.arquivo_atual:
            return

        duracao = self.player.duracao()
        posicao = self.player.posicao()

        if duracao > 0:
            if not self.barra_progresso.isSliderDown():
                self.barra_progresso.setValue(int(posicao / duracao * 1000))
            self.tempo_atual.setText(self._formatar_tempo(posicao))
            self.tempo_total.setText(self._formatar_tempo(duracao))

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
    # Embaralhar e fila
    # ------------------------------------------------------------------
    def _embaralhar(self) -> None:
        if not self.arquivos_biblioteca:
            self.statusBar().showMessage("A biblioteca está vazia.")
            return

        atual = self.player.arquivo_atual
        nova_ordem = embaralhar_lista(self.arquivos_biblioteca, atual)
        self._preencher_lista(nova_ordem)
        self._atualizar_rotulo_biblioteca()
        self.statusBar().showMessage("Biblioteca embaralhada.")

    def _adicionar_a_fila(self) -> None:
        selecionados = self.lista_biblioteca.selectedItems()
        if not selecionados:
            self.statusBar().showMessage("Selecione uma música na biblioteca primeiro.")
            return

        for item in selecionados:
            caminho = item.data(Qt.ItemDataRole.UserRole)
            if not caminho:
                continue
            self.fila.append(caminho)

        self._atualizar_lista_fila()
        self.statusBar().showMessage("Música(s) adicionada(s) à fila.")

    def _atualizar_lista_fila(self) -> None:
        self.lista_fila.clear()

        for caminho in self.fila:
            item = QListWidgetItem(Path(caminho).stem)
            item.setData(Qt.ItemDataRole.UserRole, caminho)
            item.setToolTip(caminho)
            self.lista_fila.addItem(item)

        if self.fila:
            self.rotulo_fila.setText(f"{len(self.fila)} música(s) na fila")
        else:
            self.rotulo_fila.setText("A fila está vazia")

    def _tocar_item_fila(self, item: QListWidgetItem) -> None:
        caminho = item.data(Qt.ItemDataRole.UserRole)
        if not caminho:
            return

        linha = self.lista_fila.row(item)
        if linha >= 0:
            self.fila.pop(linha)
            self.lista_fila.takeItem(linha)

        self._atualizar_lista_fila()
        self._tocar_arquivo(caminho)

    def _limpar_fila(self) -> None:
        self.fila.clear()
        self.lista_fila.clear()
        self._atualizar_lista_fila()
        self.statusBar().showMessage("Fila limpa.")

    # ------------------------------------------------------------------
    # Estado inicial e fechamento
    # ------------------------------------------------------------------
    def _restaurar_estado(self) -> None:
        """Restaura volume, tema, biblioteca e a última música carregada."""
        self.barra_volume.blockSignals(True)
        self.barra_volume.setValue(self.config.volume)
        self.barra_volume.blockSignals(False)
        self.player.definir_volume(self.config.volume)

        self.combo_tema.blockSignals(True)
        self.combo_tema.setCurrentText(self.config.tema)
        self.combo_tema.blockSignals(False)

        self._carregar_biblioteca()

        ultima = self.config.ultima_musica
        if ultima and Path(ultima).is_file() and self.player.carregar(ultima):
            self._atualizar_info(ultima)
            self._sincronizar_indice()
            self.statusBar().showMessage(
                "Última música carregada. Pressione Tocar para continuar."
            )

        if not self.player.disponivel:
            self.statusBar().showMessage(
                "python-vlc não encontrado: a reprodução está desativada."
            )

    def closeEvent(self, event) -> None:
        """Salva as preferências e encerra o VLC ao fechar a janela."""
        self.config.salvar()
        self.player.parar()
        super().closeEvent(event)
