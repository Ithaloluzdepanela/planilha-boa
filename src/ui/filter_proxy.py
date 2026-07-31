"""Proxy model com filtro por canal (texto) e tipo de história (exato)."""

from __future__ import annotations

from PySide6.QtCore import QSortFilterProxyModel, Qt

from src.ui.table_model import COLUNAS

COL_CANAL = [i for i, (campo, _) in enumerate(COLUNAS) if campo == "canal"][0]
COL_TIPO = [i for i, (campo, _) in enumerate(COLUNAS) if campo == "tipo_historia"][0]


class VideoFilterProxyModel(QSortFilterProxyModel):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._texto_canal = ""
        self._tipo_historia = ""
        self.setSortRole(Qt.EditRole)

    def set_filtro_canal(self, texto: str) -> None:
        self._texto_canal = texto.strip().lower()
        self.invalidateFilter()

    def set_filtro_tipo(self, tipo: str) -> None:
        self._tipo_historia = tipo
        self.invalidateFilter()

    def filterAcceptsRow(self, source_row, source_parent) -> bool:
        model = self.sourceModel()

        if self._texto_canal:
            idx = model.index(source_row, COL_CANAL, source_parent)
            canal = str(model.data(idx, Qt.DisplayRole) or "").lower()
            if self._texto_canal not in canal:
                return False

        if self._tipo_historia:
            idx = model.index(source_row, COL_TIPO, source_parent)
            tipo = str(model.data(idx, Qt.DisplayRole) or "")
            if tipo != self._tipo_historia:
                return False

        return True
