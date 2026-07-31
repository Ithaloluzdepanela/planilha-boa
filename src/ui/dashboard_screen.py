"""Tela de padrões: stat cards + gráficos matplotlib sobre os dados coletados."""

from __future__ import annotations

from PySide6.QtCore import Qt, QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QGridLayout, QFrame, QLabel,
    QScrollArea, QPushButton, QTableWidget, QTableWidgetItem, QHeaderView,
)
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure
from matplotlib.ticker import MaxNLocator

from src import analysis
from src.config import ACCENT_COLOR, OBSIDIAN_VAULT_NOME
from src.formatting import formatar_numero
from src.theme import aplicar_estilo_matplotlib, BORDER, TEXT

aplicar_estilo_matplotlib()


def _stat_card(valor: str, rotulo: str) -> QFrame:
    card = QFrame()
    card.setObjectName("card")
    layout = QVBoxLayout(card)
    layout.setContentsMargins(18, 16, 18, 16)
    lbl_valor = QLabel(valor)
    lbl_valor.setObjectName("statValue")
    lbl_rotulo = QLabel(rotulo)
    lbl_rotulo.setObjectName("statLabel")
    layout.addWidget(lbl_valor)
    layout.addWidget(lbl_rotulo)
    return card


class DashboardScreen(QWidget):
    def __init__(self, storage, parent=None):
        super().__init__(parent)
        self.storage = storage
        self._construir_ui()
        self.atualizar()

    def _construir_ui(self):
        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QScrollArea.NoFrame)
        outer.addWidget(scroll)

        conteudo = QWidget()
        self.layout_conteudo = QVBoxLayout(conteudo)
        self.layout_conteudo.setContentsMargins(24, 24, 24, 24)
        self.layout_conteudo.setSpacing(16)
        scroll.setWidget(conteudo)

        titulo = QLabel("Padrões")
        titulo.setObjectName("pageTitle")
        self.layout_conteudo.addWidget(titulo)

        self.cards_container = QGridLayout()
        self.cards_container.setSpacing(12)
        self.layout_conteudo.addLayout(self.cards_container)

        self.graficos_container = QGridLayout()
        self.graficos_container.setSpacing(12)
        self.layout_conteudo.addLayout(self.graficos_container)

        self.musicas_label = QLabel()
        self.musicas_label.setObjectName("pageTitle")
        self.layout_conteudo.addWidget(self.musicas_label)
        self.tabela_musicas = QTableWidget(0, 2)
        self.tabela_musicas.setHorizontalHeaderLabels(["Música / Artista", "Canais que cobriram"])
        self.tabela_musicas.horizontalHeader().setStretchLastSection(True)
        self.tabela_musicas.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeToContents)
        self.tabela_musicas.verticalHeader().setVisible(False)
        self.tabela_musicas.setEditTriggers(QTableWidget.NoEditTriggers)
        self.layout_conteudo.addWidget(self.tabela_musicas)

        self.musicas_vazio = QLabel("Nenhuma música coberta por mais de um canal ainda.")
        self.musicas_vazio.setObjectName("statLabel")
        self.musicas_vazio.setAlignment(Qt.AlignCenter)
        self.musicas_vazio.setContentsMargins(0, 24, 0, 24)
        self.layout_conteudo.addWidget(self.musicas_vazio)

        self.top_label = QLabel("Top 10 por Score de Engajamento")
        self.top_label.setObjectName("pageTitle")
        self.layout_conteudo.addWidget(self.top_label)
        self.tabela_top = QTableWidget(0, 5)
        self.tabela_top.setHorizontalHeaderLabels(
            ["Canal", "Título", "Score", "Views", "Nota Obsidian"]
        )
        header_top = self.tabela_top.horizontalHeader()
        header_top.setStretchLastSection(False)
        header_top.setSectionResizeMode(0, QHeaderView.ResizeToContents)
        header_top.setSectionResizeMode(1, QHeaderView.Stretch)
        header_top.setSectionResizeMode(2, QHeaderView.ResizeToContents)
        header_top.setSectionResizeMode(3, QHeaderView.ResizeToContents)
        header_top.setSectionResizeMode(4, QHeaderView.ResizeToContents)
        self.tabela_top.setColumnWidth(4, 160)
        self.tabela_top.verticalHeader().setVisible(False)
        self.tabela_top.setEditTriggers(QTableWidget.NoEditTriggers)
        self.layout_conteudo.addWidget(self.tabela_top)

    def _ajustar_altura_tabela(self, tabela: QTableWidget, linhas_min: int = 1) -> None:
        """Redimensiona a tabela pra caber todas as linhas sem scrollbar interna."""
        linhas = max(tabela.rowCount(), linhas_min)
        altura_linhas = sum(tabela.rowHeight(i) for i in range(tabela.rowCount())) or linhas * 30
        altura = tabela.horizontalHeader().height() + altura_linhas + 2 * tabela.frameWidth()
        tabela.setMinimumHeight(altura)
        tabela.setMaximumHeight(altura)

    def _limpar_layout(self, layout):
        while layout.count():
            item = layout.takeAt(0)
            w = item.widget()
            if w:
                w.deleteLater()

    def atualizar(self):
        videos = self.storage.videos
        self._limpar_layout(self.cards_container)
        self._limpar_layout(self.graficos_container)

        # --- Stat cards ---
        total = len(videos)
        duracao_media = sum(v.duracao_min for v in videos) / total if total else 0
        tempo_revelacao = analysis.tempo_medio_primeira_revelacao(videos)
        score_medio = sum(v.score_engajamento for v in videos) / total if total else 0

        cards = [
            _stat_card(str(total), "Vídeos catalogados"),
            _stat_card(f"{duracao_media:.1f} min", "Duração média"),
            _stat_card(f"{tempo_revelacao:.0f} s", "Tempo médio até 1ª revelação"),
            _stat_card(f"{score_medio:.4f}", "Score de engajamento médio"),
        ]
        for i, card in enumerate(cards):
            self.cards_container.addWidget(card, 0, i)

        if not videos:
            aviso = QLabel("Adicione vídeos para ver os gráficos de padrões aqui.")
            aviso.setObjectName("statLabel")
            self.graficos_container.addWidget(aviso, 0, 0)
            self.tabela_musicas.setRowCount(0)
            self.tabela_musicas.setVisible(False)
            self.musicas_vazio.setVisible(True)
            self.tabela_top.setRowCount(0)
            self._ajustar_altura_tabela(self.tabela_top)
            self.musicas_label.setText("Músicas/Artistas Repetidos Entre Canais")
            return

        # --- Histograma de duração ---
        fig1 = Figure(figsize=(4.5, 3.2), tight_layout=True)
        ax1 = fig1.add_subplot(111)
        contagens, bordas_bin, patches = ax1.hist(
            analysis.duracoes(videos), bins=8, color=ACCENT_COLOR,
            edgecolor=BORDER, linewidth=1.2, rwidth=0.6,
        )
        for contagem, patch in zip(contagens, patches):
            if contagem > 0:
                ax1.text(
                    patch.get_x() + patch.get_width() / 2, contagem,
                    f"{int(contagem)}", ha="center", va="bottom",
                    color=TEXT, fontsize=8, fontweight="bold",
                )
        ax1.yaxis.set_major_locator(MaxNLocator(integer=True))
        ax1.set_title("DISTRIBUIÇÃO DE DURAÇÃO")
        ax1.set_xlabel("MINUTOS")
        ax1.set_ylabel("QTD. VÍDEOS")
        fig1.subplots_adjust(left=0.16)
        canvas1 = FigureCanvasQTAgg(fig1)
        self.graficos_container.addWidget(self._envolver_grafico(canvas1), 0, 0)

        # --- Engajamento médio por tipo de história ---
        eng_por_tipo = analysis.engajamento_medio_por_tipo(videos)
        fig2 = Figure(figsize=(4.5, 3.2), tight_layout=True)
        ax2 = fig2.add_subplot(111)
        tipos = list(eng_por_tipo.keys())
        valores = list(eng_por_tipo.values())
        barras = ax2.barh(tipos, valores, color=ACCENT_COLOR, edgecolor=BORDER, linewidth=1.2, height=0.5)
        maior_valor = max(valores) if valores else 0
        for barra, valor in zip(barras, valores):
            ax2.text(
                barra.get_width() + maior_valor * 0.02, barra.get_y() + barra.get_height() / 2,
                f"{valor:.4f}", ha="left", va="center",
                color=TEXT, fontsize=8, fontweight="bold",
            )
        ax2.set_xlim(right=maior_valor * 1.2 if maior_valor else 1)
        ax2.set_title("ENGAJAMENTO MÉDIO POR TIPO DE HISTÓRIA")
        ax2.set_xlabel("SCORE DE ENGAJAMENTO")
        ax2.grid(axis="x", linewidth=0.6)
        ax2.grid(axis="y", visible=False)
        fig2.subplots_adjust(left=0.32)
        canvas2 = FigureCanvasQTAgg(fig2)
        self.graficos_container.addWidget(self._envolver_grafico(canvas2), 0, 1)

        # --- Duração x engajamento ---
        pares = analysis.duracao_x_engajamento(videos)
        fig3 = Figure(figsize=(4.5, 3.2), tight_layout=True)
        ax3 = fig3.add_subplot(111)
        if pares:
            xs, ys = zip(*pares)
            ax3.scatter(xs, ys, color=ACCENT_COLOR, edgecolor=BORDER, linewidth=1.0, s=70)
        ax3.set_title("DURAÇÃO × ENGAJAMENTO")
        ax3.set_xlabel("DURAÇÃO (MIN)")
        ax3.set_ylabel("SCORE DE ENGAJAMENTO")
        fig3.subplots_adjust(left=0.1)
        canvas3 = FigureCanvasQTAgg(fig3)
        self.graficos_container.addWidget(self._envolver_grafico(canvas3), 1, 0, 1, 2)

        # --- Músicas repetidas ---
        self.musicas_label.setText("Músicas/Artistas Repetidos Entre Canais")
        repetidas = analysis.musicas_repetidas(videos)
        self.tabela_musicas.setRowCount(len(repetidas))
        for row, (musica, qtd, canais) in enumerate(repetidas):
            self.tabela_musicas.setItem(row, 0, QTableWidgetItem(musica))
            self.tabela_musicas.setItem(row, 1, QTableWidgetItem(f"{qtd} canais: {', '.join(sorted(canais))}"))
        self.tabela_musicas.setVisible(bool(repetidas))
        self.musicas_vazio.setVisible(not repetidas)
        if repetidas:
            self._ajustar_altura_tabela(self.tabela_musicas)

        # --- Top 10 por engajamento ---
        top = analysis.top_por_engajamento(videos, n=10)
        self.tabela_top.setRowCount(len(top))
        for row, v in enumerate(top):
            self.tabela_top.setItem(row, 0, QTableWidgetItem(v.canal))
            self.tabela_top.setItem(row, 1, QTableWidgetItem(v.titulo))
            self.tabela_top.setItem(row, 2, QTableWidgetItem(f"{v.score_engajamento:.4f}"))
            self.tabela_top.setItem(row, 3, QTableWidgetItem(formatar_numero(v.views)))

            if v.nota_obsidian:
                btn = QPushButton("Abrir no Obsidian")
                btn.setObjectName("secondary")
                btn.clicked.connect(lambda _, caminho=v.nota_obsidian: self._abrir_obsidian(caminho))
                self.tabela_top.setCellWidget(row, 4, btn)
            else:
                self.tabela_top.setItem(row, 4, QTableWidgetItem(""))

        self._ajustar_altura_tabela(self.tabela_top)

    def _envolver_grafico(self, canvas) -> QFrame:
        card = QFrame()
        card.setObjectName("card")
        layout = QVBoxLayout(card)
        layout.setContentsMargins(8, 8, 8, 8)
        layout.addWidget(canvas)
        return card

    def _abrir_obsidian(self, caminho_relativo: str):
        uri = f"obsidian://open?vault={OBSIDIAN_VAULT_NOME}&file={caminho_relativo}"
        QDesktopServices.openUrl(QUrl(uri))
