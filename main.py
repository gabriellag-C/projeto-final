import sys
from PySide6.QtWidgets import QApplication
from modelo.academia import Academia
from interface.janela_principal import JanelaPrincipal


# Botão de ligar o sistema: inicia o programa, cria a Academia e abre a tela da recepção
if __name__ == "__main__":
    app = QApplication(sys.argv)

    sistema_academia = Academia()
    janela = JanelaPrincipal(sistema_academia)
    janela.show()

    sys.exit(app.exec())