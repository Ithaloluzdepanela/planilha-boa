"""Tela de formulário: adicionar / editar um vídeo."""

from __future__ import annotations

from datetime import date
from urllib.parse import urlparse

from PySide6.QtCore import Signal, QDate, QUrl, Qt
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QFormLayout, QLineEdit, QComboBox, QDateEdit,
    QDoubleSpinBox, QSpinBox, QTextEdit, QPushButton, QHBoxLayout, QLabel,
    QMessageBox, QScrollArea,
)

from src.config import OBSIDIAN_VAULT_NOME
from src.models import Video


def url_valida(url: str) -> bool:
    try:
        resultado = urlparse(url)
        return all([resultado.scheme in ("http", "https"), resultado.netloc])
    except ValueError:
        return False


class FormScreen(QWidget):
    salvo = Signal(Video)

    def __init__(self, storage, parent=None):
        super().__init__(parent)
        self.storage = storage
        self._editando_id: str | None = None
        self._construir_ui()

    def _construir_ui(self):
        outer = QVBoxLayout(self)
        outer.setContentsMargins(24, 24, 24, 24)

        self.titulo_pagina = QLabel("Adicionar Vídeo")
        self.titulo_pagina.setObjectName("pageTitle")
        outer.addWidget(self.titulo_pagina)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QScrollArea.NoFrame)

        scroll_conteudo = QWidget()
        scroll_layout = QHBoxLayout(scroll_conteudo)
        scroll_layout.setContentsMargins(0, 0, 0, 0)

        coluna = QWidget()
        coluna.setMaximumWidth(720)
        form = QFormLayout(coluna)
        form.setSpacing(8)
        form.setLabelAlignment(Qt.AlignLeft)

        scroll_layout.addWidget(coluna)
        scroll_layout.addStretch()

        self.campo_canal = QLineEdit()
        self.campo_titulo = QLineEdit()
        self.campo_musica = QLineEdit()
        self.campo_url = QLineEdit()
        self.campo_gancho = QTextEdit()
        self.campo_gancho.setFixedHeight(50)

        self.campo_duracao = QDoubleSpinBox()
        self.campo_duracao.setRange(0, 999)
        self.campo_duracao.setDecimals(1)
        self.campo_duracao.setSuffix(" min")

        self.campo_revelacao = QSpinBox()
        self.campo_revelacao.setRange(0, 99999)
        self.campo_revelacao.setSuffix(" s")

        self.campo_tipo = QComboBox()
        self.campo_tipo.setEditable(True)
        self._recarregar_tipos()

        self.campo_cta = QLineEdit()

        self.campo_views = QSpinBox()
        self.campo_views.setRange(0, 2_000_000_000)
        self.campo_likes = QSpinBox()
        self.campo_likes.setRange(0, 2_000_000_000)
        self.campo_comentarios = QSpinBox()
        self.campo_comentarios.setRange(0, 2_000_000_000)

        self.campo_data = QDateEdit()
        self.campo_data.setCalendarPopup(True)
        self.campo_data.setDate(QDate.currentDate())

        self.campo_nota_obsidian = QLineEdit()
        self.campo_nota_obsidian.setPlaceholderText("caminho/relativo/no/vault.md (opcional)")

        nota_row = QHBoxLayout()
        nota_row.setContentsMargins(0, 0, 0, 0)
        nota_row.addWidget(self.campo_nota_obsidian)
        self.btn_abrir_obsidian = QPushButton("Abrir no Obsidian")
        self.btn_abrir_obsidian.setObjectName("secondary")
        self.btn_abrir_obsidian.clicked.connect(self._abrir_obsidian)
        nota_row.addWidget(self.btn_abrir_obsidian)
        nota_wrap = QWidget()
        nota_wrap.setLayout(nota_row)

        form.addRow("Canal *", self.campo_canal)
        form.addRow("Título *", self.campo_titulo)
        form.addRow("Música / Artista", self.campo_musica)
        form.addRow("URL *", self.campo_url)
        form.addRow("Gancho (abertura)", self.campo_gancho)

        form.addRow(self._linha_campos(
            ("Duração", self.campo_duracao), ("1ª revelação", self.campo_revelacao),
        ))
        form.addRow(self._linha_campos(
            ("Tipo de história *", self.campo_tipo), ("Data de publicação", self.campo_data),
        ))
        form.addRow("CTA final", self.campo_cta)
        form.addRow(self._linha_campos(
            ("Views", self.campo_views), ("Likes", self.campo_likes), ("Comentários", self.campo_comentarios),
        ))

        form.addRow("Nota no Obsidian", nota_wrap)

        scroll.setWidget(scroll_conteudo)
        outer.addWidget(scroll)

        botoes = QHBoxLayout()
        self.btn_salvar = QPushButton("Salvar")
        self.btn_cancelar = QPushButton("Cancelar")
        self.btn_cancelar.setObjectName("secondary")
        self.btn_salvar.clicked.connect(self._salvar)
        self.btn_cancelar.clicked.connect(self.limpar)
        botoes.addStretch()
        botoes.addWidget(self.btn_cancelar)
        botoes.addWidget(self.btn_salvar)
        outer.addLayout(botoes)

    def _linha_campos(self, *pares: tuple[str, QWidget]) -> QWidget:
        wrap = QWidget()
        layout = QHBoxLayout(wrap)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(16)
        for rotulo, campo in pares:
            sub = QVBoxLayout()
            sub.setSpacing(2)
            lbl = QLabel(rotulo)
            lbl.setObjectName("statLabel")
            sub.addWidget(lbl)
            sub.addWidget(campo)
            layout.addLayout(sub)
        return wrap

    def _abrir_obsidian(self):
        caminho = self.campo_nota_obsidian.text().strip()
        if not caminho:
            return
        uri = f"obsidian://open?vault={OBSIDIAN_VAULT_NOME}&file={caminho}"
        QDesktopServices.openUrl(QUrl(uri))

    def _recarregar_tipos(self):
        atual = self.campo_tipo.currentText()
        self.campo_tipo.clear()
        self.campo_tipo.addItems(self.storage.tipos_historia)
        if atual:
            self.campo_tipo.setCurrentText(atual)

    def carregar_video(self, video: Video):
        self._editando_id = video.id
        self.titulo_pagina.setText("Editar Vídeo")
        self.campo_canal.setText(video.canal)
        self.campo_titulo.setText(video.titulo)
        self.campo_musica.setText(video.musica)
        self.campo_url.setText(video.url)
        self.campo_gancho.setPlainText(video.gancho)
        self.campo_duracao.setValue(video.duracao_min)
        self.campo_revelacao.setValue(int(video.tempo_primeira_revelacao_seg))
        self._recarregar_tipos()
        self.campo_tipo.setCurrentText(video.tipo_historia)
        self.campo_cta.setText(video.cta)
        self.campo_views.setValue(video.views)
        self.campo_likes.setValue(video.likes)
        self.campo_comentarios.setValue(video.comentarios)
        if video.data_publicacao:
            self.campo_data.setDate(QDate.fromString(video.data_publicacao, "yyyy-MM-dd"))
        self.campo_nota_obsidian.setText(video.nota_obsidian)

    def limpar(self):
        self._editando_id = None
        self.titulo_pagina.setText("Adicionar Vídeo")
        self.campo_canal.clear()
        self.campo_titulo.clear()
        self.campo_musica.clear()
        self.campo_url.clear()
        self.campo_gancho.clear()
        self.campo_duracao.setValue(0)
        self.campo_revelacao.setValue(0)
        self._recarregar_tipos()
        self.campo_tipo.setCurrentIndex(0 if self.campo_tipo.count() else -1)
        self.campo_cta.clear()
        self.campo_views.setValue(0)
        self.campo_likes.setValue(0)
        self.campo_comentarios.setValue(0)
        self.campo_data.setDate(QDate.currentDate())
        self.campo_nota_obsidian.clear()

    def _salvar(self):
        canal = self.campo_canal.text().strip()
        titulo = self.campo_titulo.text().strip()
        url = self.campo_url.text().strip()
        tipo = self.campo_tipo.currentText().strip()

        if not canal or not titulo or not tipo:
            QMessageBox.warning(self, "Campos obrigatórios", "Preencha Canal, Título e Tipo de história.")
            return

        if not url_valida(url):
            QMessageBox.warning(self, "URL inválida", "Informe uma URL válida (http/https).")
            return

        for campo, valor in (
            ("Duração", self.campo_duracao.value()),
            ("Tempo até 1ª revelação", self.campo_revelacao.value()),
            ("Views", self.campo_views.value()),
            ("Likes", self.campo_likes.value()),
            ("Comentários", self.campo_comentarios.value()),
        ):
            if valor < 0:
                QMessageBox.warning(self, "Valor inválido", f"{campo} não pode ser negativo.")
                return

        video = Video(
            canal=canal,
            titulo=titulo,
            musica=self.campo_musica.text().strip(),
            url=url,
            gancho=self.campo_gancho.toPlainText().strip(),
            duracao_min=self.campo_duracao.value(),
            tempo_primeira_revelacao_seg=self.campo_revelacao.value(),
            tipo_historia=tipo,
            cta=self.campo_cta.text().strip(),
            views=self.campo_views.value(),
            likes=self.campo_likes.value(),
            comentarios=self.campo_comentarios.value(),
            data_publicacao=self.campo_data.date().toString("yyyy-MM-dd"),
            nota_obsidian=self.campo_nota_obsidian.text().strip(),
        )

        if self._editando_id:
            video.id = self._editando_id
            self.storage.atualizar(video)
        else:
            self.storage.adicionar(video)

        self.salvo.emit(video)
        self.limpar()
