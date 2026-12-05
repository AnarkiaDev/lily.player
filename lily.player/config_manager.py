"""
Gerenciamento das configurações da Lily.

O arquivo config.json fica ao lado deste módulo e guarda:
- pastas_musicas: lista de pastas adicionadas pelo usuário;
- ultima_musica: caminho da última música reproduzida;
- tema: nome do tema atual ("Bocchi", "Oyasumi Punpun", "Hotline Miami",
  "DDLC", "Neon Synth", "Matrix" ou "LCD");
- volume: volume do player (0 a 100).
"""

import json
from copy import deepcopy
from pathlib import Path

# Caminho padrão: mesma pasta dos arquivos do projeto.
CAMINHO_PADRAO = Path(__file__).resolve().parent / "config.json"

# Estrutura base usada quando o arquivo ainda não existe.
CONFIG_PADRAO = {
    "pastas_musicas": [],
    "ultima_musica": "",
    "tema": "Bocchi",
    "volume": 70,
}

TEMAS_VALIDOS = (
    "Bocchi",
    "Oyasumi Punpun",
    "Hotline Miami",
    "DDLC",
    "Neon Synth",
    "Matrix",
    "LCD",
)


class ConfigManager:
    """Lê, valida e salva o config.json da aplicação."""

    def __init__(self, caminho: str | Path | None = None):
        self.caminho = Path(caminho) if caminho else CAMINHO_PADRAO
        self.dados = deepcopy(CONFIG_PADRAO)
        self.carregar()

    # ------------------------------------------------------------------
    # Leitura e gravação
    # ------------------------------------------------------------------
    def carregar(self) -> dict:
        """Carrega o arquivo; se não existir ou estiver inválido, usa os padrões."""
        if not self.caminho.exists():
            self.salvar()
            return self.dados

        try:
            with open(self.caminho, "r", encoding="utf-8") as arquivo:
                salvos = json.load(arquivo)
        except (OSError, json.JSONDecodeError) as erro:
            print(f"[Lily] Não foi possível ler {self.caminho}: {erro}")
            return self.dados

        if not isinstance(salvos, dict):
            return self.dados

        # Mantém todas as chaves esperadas, mesmo em configs antigos.
        for chave, valor_padrao in CONFIG_PADRAO.items():
            self.dados[chave] = salvos.get(chave, deepcopy(valor_padrao))

        self._validar()
        return self.dados

    def salvar(self) -> bool:
        """Grava as configurações atuais no disco."""
        try:
            self.caminho.parent.mkdir(parents=True, exist_ok=True)
            with open(self.caminho, "w", encoding="utf-8") as arquivo:
                json.dump(self.dados, arquivo, indent=4, ensure_ascii=False)
            return True
        except OSError as erro:
            print(f"[Lily] Não foi possível salvar {self.caminho}: {erro}")
            return False

    def _validar(self) -> None:
        """Corrige tipos e valores inválidos vindos do JSON."""
        if not isinstance(self.dados.get("pastas_musicas"), list):
            self.dados["pastas_musicas"] = []
        self.dados["pastas_musicas"] = [
            str(pasta) for pasta in self.dados["pastas_musicas"] if pasta
        ]

        if not isinstance(self.dados.get("ultima_musica"), str):
            self.dados["ultima_musica"] = ""

        if self.dados.get("tema") not in TEMAS_VALIDOS:
            self.dados["tema"] = "Bocchi"

        try:
            self.dados["volume"] = max(0, min(100, int(self.dados.get("volume", 70))))
        except (TypeError, ValueError):
            self.dados["volume"] = 70

    # ------------------------------------------------------------------
    # Propriedades de acesso rápido
    # ------------------------------------------------------------------
    @property
    def pastas_musicas(self) -> list[str]:
        return self.dados["pastas_musicas"]

    @pastas_musicas.setter
    def pastas_musicas(self, pastas: list[str]) -> None:
        self.dados["pastas_musicas"] = [str(pasta) for pasta in pastas]

    @property
    def ultima_musica(self) -> str:
        return self.dados["ultima_musica"]

    @ultima_musica.setter
    def ultima_musica(self, caminho: str) -> None:
        self.dados["ultima_musica"] = str(caminho) if caminho else ""

    @property
    def tema(self) -> str:
        return self.dados["tema"]

    @tema.setter
    def tema(self, nome: str) -> None:
        self.dados["tema"] = nome if nome in TEMAS_VALIDOS else "Bocchi"

    @property
    def volume(self) -> int:
        return self.dados["volume"]

    @volume.setter
    def volume(self, valor: int) -> None:
        self.dados["volume"] = max(0, min(100, int(valor)))

    # ------------------------------------------------------------------
    # Utilitários
    # ------------------------------------------------------------------
    def adicionar_pasta(self, pasta: str | Path) -> bool:
        """Adiciona uma pasta à biblioteca e salva. Retorna False se for repetida."""
        caminho = str(Path(pasta).expanduser().resolve())
        if caminho in self.pastas_musicas:
            return False

        self.pastas_musicas = self.pastas_musicas + [caminho]
        self.salvar()
        return True
