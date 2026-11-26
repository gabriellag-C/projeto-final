from PySide6.QtWidgets import QLabel, QMainWindow

from modelo.academia import Academia


class JanelaPrincipal(QMainWindow):
    def __init__(self, academia: Academia) -> None:
        super().__init__()
        self._academia = academia
        self.setWindowTitle("Academia")
        self.resize(900, 600)
        self.setCentralWidget(QLabel("Sistema da Academia"))
