"""Lógica de análise: agregações estatísticas sobre a lista de vídeos."""

from __future__ import annotations

from collections import Counter, defaultdict

from src.models import Video


def duracoes(videos: list[Video]) -> list[float]:
    return [v.duracao_min for v in videos]


def tempo_medio_primeira_revelacao(videos: list[Video]) -> float:
    if not videos:
        return 0.0
    return sum(v.tempo_primeira_revelacao_seg for v in videos) / len(videos)


def engajamento_medio_por_tipo(videos: list[Video]) -> dict[str, float]:
    grupos: dict[str, list[float]] = defaultdict(list)
    for v in videos:
        if v.tipo_historia:
            grupos[v.tipo_historia].append(v.score_engajamento)
    return {tipo: sum(vals) / len(vals) for tipo, vals in grupos.items()}


def musicas_repetidas(videos: list[Video]) -> list[tuple[str, int, set[str]]]:
    """Músicas/artistas analisados por mais de um canal diferente."""
    por_musica: dict[str, set[str]] = defaultdict(set)
    for v in videos:
        if v.musica:
            por_musica[v.musica].add(v.canal)

    resultado = [
        (musica, len(canais), canais)
        for musica, canais in por_musica.items()
        if len(canais) > 1
    ]
    resultado.sort(key=lambda x: x[1], reverse=True)
    return resultado


def top_por_engajamento(videos: list[Video], n: int = 10) -> list[Video]:
    return sorted(videos, key=lambda v: v.score_engajamento, reverse=True)[:n]


def duracao_x_engajamento(videos: list[Video]) -> list[tuple[float, float]]:
    return [(v.duracao_min, v.score_engajamento) for v in videos]
