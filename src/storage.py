"""Persistência: leitura/escrita direta do JSON de vídeos e tipos de história."""

from __future__ import annotations

import json
from pathlib import Path

from src.config import DADOS_PATH, TIPOS_HISTORIA_PADRAO
from src.models import Video


class Storage:
    def __init__(self, caminho: Path = DADOS_PATH):
        self.caminho = caminho
        self.videos: list[Video] = []
        self.tipos_historia: list[str] = list(TIPOS_HISTORIA_PADRAO)
        self.carregar()

    def carregar(self) -> None:
        if not self.caminho.exists():
            self.videos = []
            self.tipos_historia = list(TIPOS_HISTORIA_PADRAO)
            return

        with open(self.caminho, "r", encoding="utf-8") as f:
            data = json.load(f)

        self.videos = [Video.from_dict(v) for v in data.get("videos", [])]
        self.tipos_historia = data.get("tipos_historia", list(TIPOS_HISTORIA_PADRAO))
        for v in self.videos:
            if v.tipo_historia and v.tipo_historia not in self.tipos_historia:
                self.tipos_historia.append(v.tipo_historia)

    def salvar(self) -> None:
        self.caminho.parent.mkdir(parents=True, exist_ok=True)
        data = {
            "videos": [v.to_dict() for v in self.videos],
            "tipos_historia": self.tipos_historia,
        }
        with open(self.caminho, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def adicionar(self, video: Video) -> None:
        self.videos.append(video)
        self._registrar_tipo(video.tipo_historia)
        self.salvar()

    def atualizar(self, video: Video) -> None:
        for i, v in enumerate(self.videos):
            if v.id == video.id:
                self.videos[i] = video
                break
        self._registrar_tipo(video.tipo_historia)
        self.salvar()

    def remover(self, video_id: str) -> None:
        self.videos = [v for v in self.videos if v.id != video_id]
        self.salvar()

    def adicionar_tipo_historia(self, tipo: str) -> None:
        self._registrar_tipo(tipo)
        self.salvar()

    def _registrar_tipo(self, tipo: str) -> None:
        if tipo and tipo not in self.tipos_historia:
            self.tipos_historia.append(tipo)
