# Music Research Tracker

App desktop (PySide6) para registrar vídeos de concorrentes (music documentaries /
music analysis no YouTube) e visualizar padrões de formato automaticamente:
duração ótima, tempo até a primeira revelação, engajamento por tipo de história, etc.

Substitui a planilha manual de análise de concorrentes.

## Rodar

```bash
pip install -r requirements.txt
python main.py
```

Os dados ficam em `dados/concorrentes.json`, lidos/escritos diretamente pelo
app (sem servidor, sem banco).

## Estrutura

```
main.py                  # entry point
src/
  config.py               # caminhos, tipos de história padrão, vault Obsidian
  models.py                # dataclass Video + campos calculados (ratios, score_engajamento)
  storage.py                # leitura/escrita do JSON
  analysis.py                # agregações usadas no dashboard de Padrões
  theme.py                    # QSS escuro + rcParams do matplotlib
  ui/
    main_window.py             # QMainWindow com sidebar + telas
    table_screen.py             # Tabela (ordenação, filtro por canal/tipo)
    table_model.py               # QAbstractTableModel dos vídeos
    filter_proxy.py               # QSortFilterProxyModel (filtro canal/tipo)
    form_screen.py                 # Adicionar/editar vídeo
    dashboard_screen.py             # Padrões: stat cards + gráficos matplotlib
dados/
  concorrentes.json         # dados persistidos (com seed de exemplo)
```

## Integração com Obsidian

No formulário de edição e na tabela de Top 10 do dashboard, se o campo
`nota_obsidian` estiver preenchido (caminho relativo dentro do vault), o botão
**"Abrir no Obsidian"** dispara o URI `obsidian://open?vault=<nome>&file=<caminho>`.
O nome do vault é configurado em `src/config.py` (`OBSIDIAN_VAULT_NOME`).

## Empacotar como executável standalone

```bash
pyinstaller --onefile --windowed --name music-research-tracker main.py
```

O executável fica em `dist/music-research-tracker.exe`. Como o app lê/escreve
`dados/concorrentes.json` relativo à raiz do projeto (`src/config.py`), rode o
executável a partir da pasta do projeto ou ajuste `DADOS_PATH` em
`src/config.py` para um caminho absoluto antes de empacotar, se for distribuir
o `.exe` sozinho.
