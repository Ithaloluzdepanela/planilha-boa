"""QAbstractTableModel para a lista de vídeos, com colunas calculadas."""

from __future__ import annotations

from PySide6.QtCore import QAbstractTableModel, QModelIndex, Qt

from src.formatting import formatar_numero
from src.models import Video

COLUNAS = [
    ("canal", "Canal"),
    ("titulo", "Título"),
    ("musica", "Música/Artista"),
    ("tipo_historia", "Tipo de História"),
    ("duracao_min", "Duração (min)"),
    ("tempo_primeira_revelacao_seg", "1ª Revelação (s)"),
    ("views", "Views"),
    ("likes", "Likes"),
    ("comentarios", "Comentários"),
    ("ratio_likes", "Ratio Likes"),
    ("ratio_comentarios", "Ratio Comentários"),
    ("score_engajamento", "Score Engajamento"),
    ("data_publicacao", "Publicado em"),
]

COLUNAS_NUMERICAS = {
    "duracao_min", "tempo_primeira_revelacao_seg", "views", "likes",
    "comentarios", "ratio_likes", "ratio_comentarios", "score_engajamento",
}


class VideoTableModel(QAbstractTableModel):
    def __init__(self, videos: list[Video] | None = None, parent=None):
        super().__init__(parent)
        self._videos: list[Video] = videos or []

    def set_videos(self, videos: list[Video]) -> None:
        self.beginResetModel()
        self._videos = videos
        self.endResetModel()

    def video_at(self, row: int) -> Video:
        return self._videos[row]

    def rowCount(self, parent=QModelIndex()) -> int:
        return 0 if parent.isValid() else len(self._videos)

    def columnCount(self, parent=QModelIndex()) -> int:
        return 0 if parent.isValid() else len(COLUNAS)

    def headerData(self, section, orientation, role=Qt.DisplayRole):
        if role != Qt.DisplayRole:
            return None
        if orientation == Qt.Horizontal:
            return COLUNAS[section][1]
        return str(section + 1)

    def data(self, index: QModelIndex, role=Qt.DisplayRole):
        if not index.isValid():
            return None

        video = self._videos[index.row()]
        campo, _ = COLUNAS[index.column()]
        valor = getattr(video, campo)

        if role == Qt.DisplayRole:
            if campo in ("ratio_likes", "ratio_comentarios"):
                return f"{valor:.2%}"
            if campo == "score_engajamento":
                return f"{valor:.4f}"
            if campo == "duracao_min":
                return f"{valor:g}"
            if campo in ("views", "likes", "comentarios"):
                return formatar_numero(valor)
            return str(valor)

        if role == Qt.EditRole:
            return valor

        if role == Qt.TextAlignmentRole and campo in COLUNAS_NUMERICAS:
            return Qt.AlignRight | Qt.AlignVCenter

        return None

    def flags(self, index):
        return Qt.ItemIsEnabled | Qt.ItemIsSelectable
