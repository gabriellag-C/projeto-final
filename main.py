"""Ponto de entrada: python main.py"""
import sys

from PySide6.QtWidgets import QApplication

from interface.janela_principal import JanelaPrincipal
from modelo.academia import Academia


def main() -> int:
    app = QApplication(sys.argv)
    academia = Academia()
    janela = JanelaPrincipal(academia)
    janela.show()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
