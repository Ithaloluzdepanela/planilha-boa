"""Helpers de formatação para exibição (não afetam os valores crus persistidos)."""


def formatar_numero(valor: int | float) -> str:
    """Formata inteiros grandes com separador de milhar pt-BR: 3200000 -> '3.200.000'."""
    return f"{int(valor):,}".replace(",", ".")
