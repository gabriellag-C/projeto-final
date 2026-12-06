#Aqui no topo eu importo os componentes visuais do PySide6 (QtWidgets)
#para montar a janela, as abas, os formulários, os botões, as tabelas e 
#os pop-ups de alerta, além do Qt (QtCore) para alinhar o título.
from datetime import date
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QFormLayout,
    QTabWidget, QLabel, QLineEdit, QComboBox, QPushButton,
    QTableWidget, QTableWidgetItem, QMessageBox, QHeaderView, QDateEdit
)
from PySide6.QtCore import Qt, QDate

from modelo.academia import Academia
from modelo.aluno import Aluno
from modelo.plano import PlanoMensal, PlanoTrimestral, PlanoAnual
from interface.abas_aulas_checkin import AbaAulasColetivas, AbaCheckin


class JanelaPrincipal(QMainWindow):
    # Liga o computador da recepção e conecta a tela ao sistema da Academia
    def __init__(self, academia: Academia):
        super().__init__()
        self.academia = academia

        self.setWindowTitle("Sistema de Gestão - Academia (Grupo 3)")
        self.resize(880, 560)

        self._montar_estrutura()
        self.atualizar_tudo()

    # Organiza a tela da recepção em 3 fichas (Abas: Alunos, Aulas e Catraca/Check-in)
    def _montar_estrutura(self):
        widget_central = QWidget()
        self.setCentralWidget(widget_central)
        layout_principal = QVBoxLayout(widget_central)

        titulo = QLabel("Gestão de Academia - POO")
        titulo.setAlignment(Qt.AlignCenter)
        titulo.setStyleSheet("font-size: 20px; font-weight: bold; margin: 8px 0;")
        layout_principal.addWidget(titulo)

        self.abas = QTabWidget()
        layout_principal.addWidget(self.abas)

        self.aba_aulas = AbaAulasColetivas(self.academia, self.atualizar_tudo)
        self.aba_checkin = AbaCheckin(self.academia)

        self.abas.addTab(self._criar_aba_alunos(), "1-- Alunos e Contratos")
        self.abas.addTab(self.aba_aulas, "2-- Aulas Coletivas")
        self.abas.addTab(self.aba_checkin, "3-- Realizar Check-in")



    