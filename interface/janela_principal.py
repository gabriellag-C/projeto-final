#Aqui no topo eu importo os componentes visuais do PySide6 (QtWidgets)
#para montar a janela, as abas, os formulários, os botões, as tabelas e 
#os pop-ups de alerta, além do Qt (QtCore) para alinhar o título.
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QFormLayout,
    QTabWidget, QLabel, QLineEdit, QComboBox, QPushButton,
    QTableWidget, QTableWidgetItem, QMessageBox, QHeaderView, QSpinBox
)
from PySide6.QtCore import Qt


class JanelaPrincipal(QMainWindow):
    # Liga o computador da recepção e conecta a tela ao sistema da Academia
    def __init__(self, academia):
        super().__init__()
        self.academia = academia

        self.setWindowTitle("Sistema de Gestão - Academia (Grupo 3)")
        self.resize(820, 520)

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

        self.abas.addTab(self._criar_aba_alunos(), "1-- Alunos e Contratos")
        self.abas.addTab(self._criar_aba_aulas(), "2-- Aulas Coletivas")
        self.abas.addTab(self._criar_aba_checkin(), "3-- Realizar Check-in")



    # ====================================================================================================================================================================================================
    # ABA 1: Matricula de alunos:

    # Monta a ficha de matrícula (nome, CPF, plano) e a lista de alunos ativos
    def _criar_aba_alunos(self) -> QWidget:
        aba = QWidget()
        layout = QVBoxLayout(aba)

        form = QFormLayout()
        self.input_nome_aluno = QLineEdit()
        self.input_nome_aluno.setPlaceholderText("Ex: Maria Fulaninha")

        self.input_cpf_aluno = QLineEdit()
        self.input_cpf_aluno.setPlaceholderText("Somente 11 números")
        self.input_cpf_aluno.setMaxLength(11)

        self.combo_plano = QComboBox()
        self.combo_plano.addItems(["Mensal", "Trimestral", "Anual"])

        form.addRow("Nome Completo:", self.input_nome_aluno)
        form.addRow("CPF:", self.input_cpf_aluno)
        form.addRow("Plano Contratado:", self.combo_plano)
        layout.addLayout(form)

        self.btn_cadastrar_aluno = QPushButton("Cadastrar Aluno e Gerar Contrato")
        self.btn_cadastrar_aluno.clicked.connect(self.acao_cadastrar_aluno)
        layout.addWidget(self.btn_cadastrar_aluno)

        self.tabela_alunos = QTableWidget(0, 4)
        self.tabela_alunos.setHorizontalHeaderLabels(["Nome", "CPF", "Plano", "Status"])
        self.tabela_alunos.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.tabela_alunos.setEditTriggers(QTableWidget.NoEditTriggers)
        layout.addWidget(self.tabela_alunos)

        return aba

    # Salva a matrícula nova; se o CPF estiver errado ou repetido, avisa na tela
    def acao_cadastrar_aluno(self):
        nome = self.input_nome_aluno.text()
        cpf = self.input_cpf_aluno.text()
        plano = self.combo_plano.currentText()

        try:
            self.academia.cadastrar_aluno_com_contrato(nome, cpf, plano)
            QMessageBox.information(self, "Sucesso", f"Aluno {nome} cadastrado no plano {plano}!")
            self.input_nome_aluno.clear()
            self.input_cpf_aluno.clear()
            self.atualizar_tudo()
        except Exception as erro:
            QMessageBox.warning(self, "Erro de Validação", str(erro))


    # ========================================================================================================================================================================================================
    # ABA 2: Quadro de horários e aulas:
    

    # Monta o cadastro de turmas (aula, professor, horário, vagas) e o quadro geral
    def _criar_aba_aulas(self) -> QWidget:
        aba = QWidget()
        layout = QVBoxLayout(aba)

        form = QFormLayout()
        self.input_modalidade = QLineEdit()
        self.input_modalidade.setPlaceholderText("Ex: Spinning, Pilates, Crossfit")

        self.input_instrutor = QLineEdit()
        self.input_instrutor.setPlaceholderText("Nome do instrutor")

        self.input_horario = QLineEdit()
        self.input_horario.setPlaceholderText("Ex: Seg/Qua 18:00")

        self.spin_vagas = QSpinBox()
        self.spin_vagas.setRange(1, 50)
        self.spin_vagas.setValue(15)

        form.addRow("Modalidade:", self.input_modalidade)
        form.addRow("Instrutor:", self.input_instrutor)
        form.addRow("Horário:", self.input_horario)
        form.addRow("Capacidade Máxima:", self.spin_vagas)
        layout.addLayout(form)

        self.btn_cadastrar_aula = QPushButton("Criar Aula Coletiva")
        self.btn_cadastrar_aula.clicked.connect(self.acao_cadastrar_aula)
        layout.addWidget(self.btn_cadastrar_aula)

        self.tabela_aulas = QTableWidget(0, 4)
        self.tabela_aulas.setHorizontalHeaderLabels(["Modalidade", "Instrutor", "Horário", "Ocupação"])
        self.tabela_aulas.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.tabela_aulas.setEditTriggers(QTableWidget.NoEditTriggers)
        layout.addWidget(self.tabela_aulas)

        return aba

    # Abre uma nova turma no quadro de horários da academia
    def acao_cadastrar_aula(self):
        modalidade = self.input_modalidade.text()
        instrutor = self.input_instrutor.text()
        horario = self.input_horario.text()
        capacidade = self.spin_vagas.value()

        try:
            self.academia.cadastrar_aula(modalidade, instrutor, horario, capacidade)
            QMessageBox.information(self, "Sucesso", f"Aula de {modalidade} criada!")
            self.input_modalidade.clear()
            self.input_instrutor.clear()
            self.input_horario.clear()
            self.atualizar_tudo()
        except Exception as erro:
            QMessageBox.warning(self, "Erro ao Criar Aula", str(erro))


    # ================================================================================================================================================================================
    # ABA 3: Entrada na aula (o CHECK-IN):
   

    # Monta a tela de liberar entrada do aluno na aula e o registro de presença
    def _criar_aba_checkin(self) -> QWidget:
        aba = QWidget()
        layout = QVBoxLayout(aba)

        form = QFormLayout()
        self.combo_checkin_aluno = QComboBox()
        self.combo_checkin_aula = QComboBox()

        form.addRow("Selecione o Aluno (CPF):", self.combo_checkin_aluno)
        form.addRow("Selecione a Aula:", self.combo_checkin_aula)
        layout.addLayout(form)

        self.btn_realizar_checkin = QPushButton("Confirmar Check-in")
        self.btn_realizar_checkin.clicked.connect(self.acao_realizar_checkin)
        layout.addWidget(self.btn_realizar_checkin)

        self.tabela_checkins = QTableWidget(0, 3)
        self.tabela_checkins.setHorizontalHeaderLabels(["Aluno", "Aula", "Horário / Registro"])
        self.tabela_checkins.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.tabela_checkins.setEditTriggers(QTableWidget.NoEditTriggers)
        layout.addWidget(self.tabela_checkins)

        return aba

    # Libera a entrada na aula; se a sala lotou ou o plano não permite, bloqueia e avisa
    def acao_realizar_checkin(self):
        cpf_aluno = self.combo_checkin_aluno.currentData()
        indice_aula = self.combo_checkin_aula.currentData()

        if cpf_aluno is None or indice_aula is None:
            QMessageBox.warning(self, "Atenção", "Cadastre pelo menos um aluno e uma aula antes.")
            return

        try:
            self.academia.realizar_checkin(cpf_aluno, indice_aula)
            QMessageBox.information(self, "Check-in Confirmado", "Presença registrada com sucesso!")
            self.atualizar_tudo()
        except Exception as erro:
            QMessageBox.warning(self, "Check-in Recusado", str(erro))

    # ===============================================================================================================================================================================================
    # Atualização do painel:
  

    # Atualiza todas as listas da recepção sempre que entra um aluno, aula ou presença
    def atualizar_tudo(self):

        # Atualiza a lista de matriculados
        alunos = self.academia.listar_alunos()
        self.tabela_alunos.setRowCount(len(alunos))
        self.combo_checkin_aluno.clear()

        for row, item in enumerate(alunos):
            self.tabela_alunos.setItem(row, 0, QTableWidgetItem(item["nome"]))
            self.tabela_alunos.setItem(row, 1, QTableWidgetItem(item["cpf"]))
            self.tabela_alunos.setItem(row, 2, QTableWidgetItem(item["plano"]))
            self.tabela_alunos.setItem(row, 3, QTableWidgetItem(item["status"]))
            self.combo_checkin_aluno.addItem(f"{item['nome']} ({item['cpf']})", item["cpf"])

        # Atualiza a lotação das turmas no quadro de horários
        aulas = self.academia.listar_aulas()
        self.tabela_aulas.setRowCount(len(aulas))
        self.combo_checkin_aula.clear()

        for row, aula in enumerate(aulas):
            ocupacao = f"{aula['inscritos']}/{aula['capacidade']}"
            self.tabela_aulas.setItem(row, 0, QTableWidgetItem(aula["modalidade"]))
            self.tabela_aulas.setItem(row, 1, QTableWidgetItem(aula["instrutor"]))
            self.tabela_aulas.setItem(row, 2, QTableWidgetItem(aula["horario"]))
            self.tabela_aulas.setItem(row, 3, QTableWidgetItem(ocupacao))
            self.combo_checkin_aula.addItem(f"{aula['modalidade']} - {aula['horario']}", row)

        # Atualiza a lista de presenças confirmadas no dia
        checkins = self.academia.listar_checkins()
        self.tabela_checkins.setRowCount(len(checkins))
        for row, chk in enumerate(checkins):
            self.tabela_checkins.setItem(row, 0, QTableWidgetItem(chk["aluno"]))
            self.tabela_checkins.setItem(row, 1, QTableWidgetItem(chk["aula"]))
            self.tabela_checkins.setItem(row, 2, QTableWidgetItem(chk["horario"]))