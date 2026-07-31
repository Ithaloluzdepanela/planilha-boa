"""Configuração do app: caminhos e integração com o vault Obsidian."""

from pathlib import Path

APP_ROOT = Path(__file__).resolve().parent.parent

DADOS_DIR = APP_ROOT / "dados"
DADOS_PATH = DADOS_DIR / "concorrentes.json"

# Vault Obsidian usado só para o botão "Abrir no Obsidian" (nota_obsidian).
# Ajuste conforme necessário se o vault mudar de lugar.
OBSIDIAN_VAULT_NOME = "obsidian"

TIPOS_HISTORIA_PADRAO = [
    "Letra + contexto",
    "História + produção",
    "Sample breakdown",
    "Teoria musical",
    "Biografia",
    "Making of",
]

ACCENT_COLOR = "#ffdd00"
