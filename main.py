import sys

from PySide6.QtWidgets import QApplication

from interface.janela_principal import JanelaPrincipal
from modelo.academia import Academia

def main() -> None:
    app: QApplication = QApplication(sys.argv)
    academia: Academia = Academia()
    janela: JanelaPrincipal = JanelaPrincipal(academia)
    janela.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()