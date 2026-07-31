"""Modelo de dados: um registro de vídeo analisado."""

from __future__ import annotations

import uuid
from dataclasses import dataclass, field, asdict
from datetime import datetime, date


@dataclass
class Video:
    canal: str = ""
    titulo: str = ""
    musica: str = ""
    url: str = ""
    gancho: str = ""
    duracao_min: float = 0.0
    tempo_primeira_revelacao_seg: float = 0.0
    tipo_historia: str = ""
    cta: str = ""
    views: int = 0
    likes: int = 0
    comentarios: int = 0
    data_publicacao: str = ""  # ISO date string (YYYY-MM-DD)
    nota_obsidian: str = ""
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    criado_em: str = field(default_factory=lambda: datetime.now().isoformat(timespec="seconds"))

    @property
    def ratio_likes(self) -> float:
        return self.likes / self.views if self.views else 0.0

    @property
    def ratio_comentarios(self) -> float:
        return self.comentarios / self.views if self.views else 0.0

    @property
    def score_engajamento(self) -> float:
        """Proxy de retenção: combinação normalizada de ratio_likes e ratio_comentarios.

        Comentários pesam mais que likes porque exigem mais esforço do
        espectador e correlacionam melhor com retenção real do que views brutas.
        """
        return self.ratio_likes * 0.4 + self.ratio_comentarios * 0.6

    def to_dict(self) -> dict:
        return asdict(self)

    @staticmethod
    def from_dict(data: dict) -> "Video":
        campos_validos = {f for f in Video.__dataclass_fields__}
        filtrado = {k: v for k, v in data.items() if k in campos_validos}
        return Video(**filtrado)


def data_publicacao_valida(valor: str) -> bool:
    try:
        date.fromisoformat(valor)
        return True
    except ValueError:
        return False
