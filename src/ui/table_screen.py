"""Tela de tabela: lista, ordena, filtra e permite editar vídeos via duplo-clique."""

from __future__ import annotations

from PySide6.QtCore import Signal, Qt
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QTableView, QLineEdit, QComboBox,
    QLabel, QHeaderView,
)

from src.ui.table_model import VideoTableModel
from src.ui.filter_proxy import VideoFilterProxyModel


class TableScreen(QWidget):
    editar_solicitado = Signal(object)  # emite Video

    def __init__(self, storage, parent=None):
        super().__init__(parent)
        self.storage = storage
        self._construir_ui()
        self.atualizar()

    def _construir_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(12)

        titulo = QLabel("Vídeos Analisados")
        titulo.setObjectName("pageTitle")
        layout.addWidget(titulo)

        filtros = QHBoxLayout()
        self.busca_canal = QLineEdit()
        self.busca_canal.setPlaceholderText("Filtrar por canal…")
        self.busca_canal.setMaximumWidth(260)
        self.filtro_tipo = QComboBox()
        self.filtro_tipo.addItem("Todos os tipos", "")

        self.busca_canal.textChanged.connect(self._filtrar)
        self.filtro_tipo.currentIndexChanged.connect(self._filtrar)

        filtros.addWidget(self.busca_canal)
        filtros.addWidget(self.filtro_tipo)
        filtros.addStretch()
        layout.addLayout(filtros)

        self.model = VideoTableModel()
        self.proxy = VideoFilterProxyModel()
        self.proxy.setSourceModel(self.model)

        self.tabela = QTableView()
        self.tabela.setModel(self.proxy)
        self.tabela.setSortingEnabled(True)
        self.tabela.setAlternatingRowColors(True)
        self.tabela.setSelectionBehavior(QTableView.SelectRows)
        self.tabela.setEditTriggers(QTableView.NoEditTriggers)
        self.tabela.horizontalHeader().setSectionResizeMode(QHeaderView.Interactive)
        self.tabela.horizontalHeader().setStretchLastSection(True)
        self.tabela.verticalHeader().setVisible(False)
        self.tabela.doubleClicked.connect(self._on_duplo_clique)
        layout.addWidget(self.tabela)

    def _filtrar(self):
        self.proxy.set_filtro_canal(self.busca_canal.text())
        self.proxy.set_filtro_tipo(self.filtro_tipo.currentData() or "")

    def _on_duplo_clique(self, index):
        origem = self.proxy.mapToSource(index)
        video = self.model.video_at(origem.row())
        self.editar_solicitado.emit(video)

    def atualizar(self):
        self.model.set_videos(self.storage.videos)

        tipo_atual = self.filtro_tipo.currentData()
        self.filtro_tipo.blockSignals(True)
        self.filtro_tipo.clear()
        self.filtro_tipo.addItem("Todos os tipos", "")
        for tipo in self.storage.tipos_historia:
            self.filtro_tipo.addItem(tipo, tipo)
        idx = self.filtro_tipo.findData(tipo_atual)
        self.filtro_tipo.setCurrentIndex(idx if idx >= 0 else 0)
        self.filtro_tipo.blockSignals(False)

        self.tabela.resizeColumnsToContents()
