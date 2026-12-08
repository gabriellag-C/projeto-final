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

#Botão Cadastrar
        self.btn_cadastrar_aula = QPushButton("Criar Aula Coletiva")
        self.btn_cadastrar_aula.clicked.connect(self.acao_cadastrar_aula)
        layout.addWidget(self.btn_cadastrar_aula)

        box_inscricao = QHBoxLayout()
        self.combo_inscrever_aluno = QComboBox()
        self.combo_inscrever_aula = QComboBox()
        self.btn_inscrever_aula = QPushButton("Inscrever Aluno na Aula")
        self.btn_inscrever_aula.clicked.connect(self.acao_inscrever_em_aula)

#Botão cancelar inscrição
        self.btn_cancelar_inscricao = QPushButton("Cancelar Inscrição")
        self.btn_cancelar_inscricao.clicked.connect(self.acao_cancelar_inscricao)

        box_inscricao.addWidget(QLabel("Aluno:"))
        box_inscricao.addWidget(self.combo_inscrever_aluno, 1)
        box_inscricao.addWidget(QLabel("Aula:"))
        box_inscricao.addWidget(self.combo_inscrever_aula, 1)
        box_inscricao.addWidget(self.btn_inscrever_aula)
        box_inscricao.addWidget(self.btn_cancelar_inscricao)
        layout.addLayout(box_inscricao)

        self.tabela_aulas = QTableWidget(0, 5)
        self.tabela_aulas.setHorizontalHeaderLabels(["Modalidade", "Instrutor", "Dia", "Horário", "Ocupação"])
        self.tabela_aulas.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.tabela_aulas.setEditTriggers(QTableWidget.NoEditTriggers)
        self.tabela_aulas.setSelectionBehavior(QTableWidget.SelectRows) 
        self.tabela_aulas.cellClicked.connect(self.preencher_campos_aula)
        layout.addWidget(self.tabela_aulas)

#Botão editar e excluir aula
        box_acoes_aula = QHBoxLayout()
        self.btn_editar_aula = QPushButton("Editar Aula Selecionada")
        self.btn_editar_aula.clicked.connect(self.acao_editar_aula)
        
        self.btn_excluir_aula = QPushButton("Excluir Aula Selecionada")
        self.btn_excluir_aula.clicked.connect(self.acao_excluir_aula)
        
        box_acoes_aula.addWidget(self.btn_editar_aula)
        box_acoes_aula.addWidget(self.btn_excluir_aula)
        layout.addLayout(box_acoes_aula)

# Abre uma nova turma no quadro de horários da academia
    def acao_cadastrar_aula(self):
        modalidade = self.input_modalidade.text()
        instrutor = self.input_instrutor.text()
        dia = self.combo_dia_semana.currentText()
        qhora = self.input_horario.time()
        horario = time(qhora.hour(), qhora.minute())
        capacidade = self.spin_vagas.value()

        try:
            nova_aula = AulaColetiva(modalidade, instrutor, dia, horario, capacidade)
            self.academia.cadastrar_aula(nova_aula)
            QMessageBox.information(self, "Sucesso", f"Aula de {nova_aula.modalidade} criada!")
            self.input_modalidade.clear()
            self.input_instrutor.clear()
            self.ao_atualizar()
        except Exception as erro:
            QMessageBox.warning(self, "Erro ao Criar Aula", str(erro))

# Inscreve o aluno na aula escolhida
    def acao_inscrever_em_aula(self):
        aluno = self.combo_inscrever_aluno.currentData()
        aula = self.combo_inscrever_aula.currentData()

        if aluno is None or aula is None:
            QMessageBox.warning(self, "Atenção", "Cadastre pelo menos um aluno e uma aula antes.")
            return

        try:
            self.academia.inscrever_em_aula(aluno, aula)
            QMessageBox.information(self, "Inscrição Confirmada", f"{aluno.nome} inscrito em {aula.modalidade}!")
            self.ao_atualizar()
        except Exception as erro:
            QMessageBox.warning(self, "Inscrição Recusada", str(erro))

#Preencher os campos do formulário ao clicar em uma aula na tabela
    def preencher_campos_aula(self, row: int, column: int):
        if row < 0 or row >= len(self.academia.aulas):
            return

        aula = self.academia.aulas[row]
        self.input_modalidade.setText(aula.modalidade)
        self.input_instrutor.setText(aula.instrutor)
        
        index_dia = self.combo_dia_semana.findText(aula.dia_semana.lower())
        if index_dia >= 0:
            self.combo_dia_semana.setCurrentIndex(index_dia)
            
        self.input_horario.setTime(QTime(aula.horario.hour, aula.horario.minute))
        self.spin_vagas.setValue(aula.capacidade)

#Editar aula
    def acao_editar_aula(self):
        linha = self.tabela_aulas.currentRow()
        if linha < 0:
            QMessageBox.warning(self, "Atenção", "Selecione uma aula na tabela para editar.")
            return
        aula = self.academia.aulas[linha]
        qhora = self.input_horario.time()
        try:
            self.academia.editar_aula(
                aula,
                self.input_modalidade.text(),
                self.input_instrutor.text(),
                self.combo_dia_semana.currentText(),
                time(qhora.hour(), qhora.minute()),
                self.spin_vagas.value()
            )
            QMessageBox.information(self, "Sucesso", "Dados da aula atualizados!")
            self.input_modalidade.clear()
            self.input_instrutor.clear()
            self.ao_atualizar()
        except Exception as erro:
            QMessageBox.warning(self, "Erro ao Editar Aula", str(erro))

#Excluir aula
    def acao_excluir_aula(self):
        linha = self.tabela_aulas.currentRow()
        if linha < 0:
            QMessageBox.warning(self, "Atenção", "Selecione uma aula na tabela para excluir.")
            return
        aula = self.academia.aulas[linha]
        try:
            self.academia.excluir_aula(aula)
            QMessageBox.information(self, "Sucesso", "Aula excluída com sucesso!")
            self.input_modalidade.clear()
            self.input_instrutor.clear()
            self.ao_atualizar()
        except Exception as erro:
            QMessageBox.warning(self, "Exclusão Não Permitida", str(erro))

#cancelar inscriçãoS
    def acao_cancelar_inscricao(self):
        aluno = self.combo_inscrever_aluno.currentData()
        aula = self.combo_inscrever_aula.currentData()
        if aluno is None or aula is None:
            QMessageBox.warning(self, "Atenção", "Selecione um aluno e uma aula antes.")
            return
        try:
            self.academia.cancelar_inscricao(aluno, aula)
            QMessageBox.information(
                self, "Inscrição Cancelada", f"Inscrição de {aluno.nome} cancelada em {aula.modalidade}!"
            )
            self.ao_atualizar()
        except Exception as erro:
            QMessageBox.warning(self, "Erro ao Cancelar Inscrição", str(erro))    

# Atualiza a lotação das turmas no quadro de horários
    def atualizar(self):
        self.combo_inscrever_aluno.clear()
        for aluno in self.academia.alunos:
            self.combo_inscrever_aluno.addItem(f"{aluno.nome} ({aluno.cpf_formatado()})", aluno)

        aulas = self.academia.aulas
        self.tabela_aulas.setRowCount(len(aulas))
        self.combo_inscrever_aula.clear()

        for row, aula in enumerate(aulas):
            horario_str = aula.horario.strftime("%H:%M")
            ocupacao = f"{aula.quantidade_inscritos()}/{aula.capacidade}"

            self.tabela_aulas.setItem(row, 0, QTableWidgetItem(aula.modalidade))
            self.tabela_aulas.setItem(row, 1, QTableWidgetItem(aula.instrutor))
            self.tabela_aulas.setItem(row, 2, QTableWidgetItem(aula.dia_semana.capitalize()))
            self.tabela_aulas.setItem(row, 3, QTableWidgetItem(horario_str))
            self.tabela_aulas.setItem(row, 4, QTableWidgetItem(ocupacao))

            self.combo_inscrever_aula.addItem(
                f"{aula.modalidade} ({aula.dia_semana} {horario_str})", aula)

class AbaCheckin(QWidget):
    def __init__(self, academia: Academia):
        super().__init__()
        self.academia = academia
        self._montar_aba_checkin()

# ABA 3: Entrada na aula (o CHECK-IN): Monta a tela de liberar entrada do aluno na aula e o registro de presença

    def _montar_aba_checkin(self):
        layout = QVBoxLayout(self)

        form = QFormLayout()
        self.combo_checkin_aluno = QComboBox()

        form.addRow("Selecione o Aluno (CPF):", self.combo_checkin_aluno)
        layout.addLayout(form)

        self.btn_realizar_checkin = QPushButton("Confirmar Check-in")
        self.btn_realizar_checkin.clicked.connect(self.acao_realizar_checkin)
        layout.addWidget(self.btn_realizar_checkin)

        self.tabela_checkins = QTableWidget(0, 3)
        self.tabela_checkins.setHorizontalHeaderLabels(["Aluno", "CPF", "Horário / Registro"])
        self.tabela_checkins.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.tabela_checkins.setEditTriggers(QTableWidget.NoEditTriggers)
        layout.addWidget(self.tabela_checkins)

# Libera a entrada na aula; se a sala lotou ou o plano não permite, bloqueia e avisa

    def acao_realizar_checkin(self):
        aluno = self.combo_checkin_aluno.currentData()

        if aluno is None:
            QMessageBox.warning(self, "Atenção", "Cadastre pelo menos um aluno antes.")
            return

        try:
            self.academia.registrar_checkin(aluno)
            QMessageBox.information(self, "Check-in Confirmado", "Presença registrada com sucesso!")
            self.atualizar()
        except Exception as erro:
            QMessageBox.warning(self, "Check-in Recusado", str(erro))

# Atualiza a lista de presenças confirmadas no dia

    def atualizar(self):
        self.combo_checkin_aluno.clear()
        for aluno in self.academia.alunos:
            self.combo_checkin_aluno.addItem(f"{aluno.nome} ({aluno.cpf_formatado()})", aluno)

        checkins = self.academia.listar_checkins()
        self.tabela_checkins.setRowCount(len(checkins))
        for row, chk in enumerate(checkins):
            data_hora_str = chk.data_hora.strftime("%d/%m/%Y %H:%M:%S")
            self.tabela_checkins.setItem(row, 0, QTableWidgetItem(chk.aluno.nome))
            self.tabela_checkins.setItem(row, 1, QTableWidgetItem(chk.aluno.cpf_formatado()))
            self.tabela_checkins.setItem(row, 2, QTableWidgetItem(data_hora_str))