"""Entry point: Music Research Tracker."""

import sys

from PySide6.QtWidgets import QApplication

from src.theme import QSS
from src.ui.main_window import MainWindow


def main():
    app = QApplication(sys.argv)
    app.setStyleSheet(QSS)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
