"""Janela principal: sidebar de navegação + telas empilhadas."""

from __future__ import annotations

from PySide6.QtWidgets import QMainWindow, QWidget, QHBoxLayout, QListWidget, QStackedWidget, QListWidgetItem
from PySide6.QtCore import Qt

from src.storage import Storage
from src.ui.table_screen import TableScreen
from src.ui.form_screen import FormScreen
from src.ui.dashboard_screen import DashboardScreen


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Music Research Tracker")
        self.resize(1280, 800)

        self.storage = Storage()

        central = QWidget()
        layout = QHBoxLayout(central)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        self.setCentralWidget(central)

        self.sidebar = QListWidget()
        self.sidebar.setObjectName("sidebar")
        self.sidebar.setFixedWidth(200)
        for nome in ("Tabela", "Adicionar / Editar", "Padrões"):
            QListWidgetItem(nome, self.sidebar)

        self.stack = QStackedWidget()

        self.table_screen = TableScreen(self.storage)
        self.form_screen = FormScreen(self.storage)
        self.dashboard_screen = DashboardScreen(self.storage)

        self.stack.addWidget(self.table_screen)
        self.stack.addWidget(self.form_screen)
        self.stack.addWidget(self.dashboard_screen)

        layout.addWidget(self.sidebar)
        layout.addWidget(self.stack)

        self.sidebar.currentRowChanged.connect(self._trocar_tela)
        self.sidebar.setCurrentRow(0)

        self.table_screen.editar_solicitado.connect(self._editar_video)
        self.form_screen.salvo.connect(self._on_video_salvo)

    def _trocar_tela(self, index: int):
        self.stack.setCurrentIndex(index)
        if index == 0:
            self.table_screen.atualizar()
        elif index == 2:
            self.dashboard_screen.atualizar()

    def _editar_video(self, video):
        self.form_screen.carregar_video(video)
        self.sidebar.setCurrentRow(1)

    def _on_video_salvo(self, video):
        self.table_screen.atualizar()
        self.dashboard_screen.atualizar()
        self.sidebar.setCurrentRow(0)
