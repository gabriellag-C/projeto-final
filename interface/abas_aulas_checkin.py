from datetime import time
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QFormLayout, QLabel,
    QLineEdit, QComboBox, QPushButton, QTableWidget,
    QTableWidgetItem, QMessageBox, QHeaderView, QSpinBox, QTimeEdit)

from PySide6.QtCore import QTime
from modelo.academia import Academia
from modelo.aulas_coletivas import AulaColetiva

class AbaAulasColetivas(QWidget):
    def __init__(self, academia: Academia, ao_atualizar):
        super().__init__()
        self.academia = academia
        self.ao_atualizar = ao_atualizar
        self._montar_aba_aulas()
 
# ABA 2: Quadro de horários e aulas: monta o cadastro de turmas (aula, professor, horário, vagas) e o quadro geral

    def _montar_aba_aulas(self):
        layout = QVBoxLayout(self)

        form = QFormLayout()
        self.input_modalidade = QLineEdit()
        self.input_modalidade.setPlaceholderText("Ex: Spinning, Pilates, Crossfit")

        self.input_instrutor = QLineEdit()
        self.input_instrutor.setPlaceholderText("Nome do instrutor")

        self.combo_dia_semana = QComboBox()
        self.combo_dia_semana.addItems([
            "segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo"
        ])

        self.input_horario = QTimeEdit()
        self.input_horario.setTime(QTime(18, 0))
        self.input_horario.setDisplayFormat("HH:mm")

        self.spin_vagas = QSpinBox()
        self.spin_vagas.setRange(1, 50)
        self.spin_vagas.setValue(15)

        form.addRow("Modalidade:", self.input_modalidade)
        form.addRow("Instrutor:", self.input_instrutor)
        form.addRow("Dia da Semana:", self.combo_dia_semana)
        form.addRow("Horário:", self.input_horario)
        form.addRow("Capacidade Máxima:", self.spin_vagas)
        layout.addLayout(form)

        self.btn_cadastrar_aula = QPushButton("Criar Aula Coletiva")
        self.btn_cadastrar_aula.clicked.connect(self.acao_cadastrar_aula)
        layout.addWidget(self.btn_cadastrar_aula)

        box_inscricao = QHBoxLayout()
        self.combo_inscrever_aluno = QComboBox()
        self.combo_inscrever_aula = QComboBox()
        self.btn_inscrever_aula = QPushButton("Inscrever Aluno na Aula")
        self.btn_inscrever_aula.clicked.connect(self.acao_inscrever_em_aula)

        box_inscricao.addWidget(QLabel("Aluno:"))
        box_inscricao.addWidget(self.combo_inscrever_aluno, 1)
        box_inscricao.addWidget(QLabel("Aula:"))
        box_inscricao.addWidget(self.combo_inscrever_aula, 1)
        box_inscricao.addWidget(self.btn_inscrever_aula)
        layout.addLayout(box_inscricao)
