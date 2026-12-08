#Aqui no topo eu importo os componentes visuais do PySide6 (QtWidgets)
#para montar a janela, as abas, os formulários, os botões, as tabelas e 
#os pop-ups de alerta, além do Qt (QtCore) para alinhar o título.
from datetime import date
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout,QHBoxLayout, QFormLayout,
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
        self.aba_relatorios = self._criar_aba_relatorios()

        self.abas.addTab(self._criar_aba_alunos(), "1-- Alunos e Contratos")
        self.abas.addTab(self.aba_aulas, "2-- Aulas Coletivas")
        self.abas.addTab(self.aba_checkin, "3-- Realizar Check-in")
        self.abas.addTab(self.aba_relatorios, "4-- Relatórios")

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

        self.input_nascimento = QDateEdit()
        self.input_nascimento.setCalendarPopup(True)
        self.input_nascimento.setDate(QDate(2000, 1, 1))
        self.input_nascimento.setDisplayFormat("dd/MM/yyyy")

        self.input_telefone = QLineEdit()
        self.input_telefone.setPlaceholderText("DDD + Número (Ex: 84999998888)")
        self.input_telefone.setMaxLength(15)

        self.combo_plano = QComboBox()
        self.combo_plano.addItems(["Mensal", "Trimestral", "Anual"])

        self.input_inicio_plano = QDateEdit()
        self.input_inicio_plano.setCalendarPopup(True)
        self.input_inicio_plano.setDate(QDate.currentDate())
        self.input_inicio_plano.setDisplayFormat("dd/MM/yyyy")

        form.addRow("Nome Completo:", self.input_nome_aluno)
        form.addRow("CPF:", self.input_cpf_aluno)
        form.addRow("Data de Nascimento:", self.input_nascimento)
        form.addRow("Telefone:", self.input_telefone)
        form.addRow("Plano Contratado:", self.combo_plano)
        form.addRow("Início do Plano:", self.input_inicio_plano)
        
        layout.addLayout(form)

        self.btn_cadastrar_aluno = QPushButton("Cadastrar Aluno e Gerar Contrato")
        self.btn_cadastrar_aluno.clicked.connect(self.acao_cadastrar_aluno)
        layout.addWidget(self.btn_cadastrar_aluno)

        self.tabela_alunos = QTableWidget(0, 5)
        self.tabela_alunos.setHorizontalHeaderLabels(["Nome", "CPF", "Telefone", "Plano", "Valor Total"])
        self.tabela_alunos.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.tabela_alunos.setEditTriggers(QTableWidget.NoEditTriggers)
        layout.addWidget(self.tabela_alunos)

        self.tabela_alunos.setSelectionBehavior(QTableWidget.SelectRows)
        self.tabela_alunos.setSelectionMode(QTableWidget.SingleSelection)
        self.tabela_alunos.cellClicked.connect(self.preencher_campos_aluno)

        box_acoes_aluno = QHBoxLayout()
        self.btn_editar_aluno = QPushButton("Editar Aluno Selecionado")
        self.btn_editar_aluno.clicked.connect(self.acao_editar_aluno)

        self.btn_excluir_aluno = QPushButton("Excluir Aluno Selecionado")
        self.btn_excluir_aluno.clicked.connect(self.acao_excluir_aluno)

        box_acoes_aluno.addWidget(self.btn_editar_aluno)
        box_acoes_aluno.addWidget(self.btn_excluir_aluno)
        layout.addLayout(box_acoes_aluno)





        return aba

    # Salva a matrícula nova; se o CPF estiver errado ou repetido, avisa na tela
    def acao_cadastrar_aluno(self):
        nome = self.input_nome_aluno.text()
        cpf = self.input_cpf_aluno.text()
        qdata = self.input_nascimento.date()
        data_nasc = date(qdata.year(), qdata.month(), qdata.day())
        telefone = self.input_telefone.text()
        tipo_plano = self.combo_plano.currentText()

        try:
            novo_aluno = Aluno(nome, cpf, data_nasc, telefone)
            self.academia.cadastrar_aluno(novo_aluno)

            if tipo_plano == "Mensal":
                plano = PlanoMensal()
            elif tipo_plano == "Trimestral":
                plano = PlanoTrimestral()
            else:
                plano = PlanoAnual()

            qinicio = self.input_inicio_plano.date()
            data_inicio_plano = date(qinicio.year(), qinicio.month(), qinicio.day())
            contrato = self.academia.contratar_plano(novo_aluno, plano, data_inicio_plano)
            QMessageBox.information(
                self,
                "Sucesso",
                f"Aluno {novo_aluno.nome} cadastrado no plano {tipo_plano}!\nValor: R$ {contrato.plano.valor_total():.2f}"
            )
            self.input_nome_aluno.clear()
            self.input_cpf_aluno.clear()
            self.input_telefone.clear()
            self.atualizar_tudo()
        except Exception as erro:
            QMessageBox.warning(self, "Erro de Validação", str(erro))

    # Preenche os campos do formulário ao clicar em um aluno na tabela
    def preencher_campos_aluno(self, row: int, _column: int):
        alunos = self.academia.alunos
        if 0 <= row < len(alunos):
            aluno = alunos[row]
            self.input_nome_aluno.setText(aluno.nome)
            self.input_cpf_aluno.setText(aluno.cpf)
            self.input_telefone.setText(aluno.telefone)
            nasc = aluno.data_nascimento
            self.input_nascimento.setDate(QDate(nasc.year, nasc.month, nasc.day))

    # Retorna o objeto Aluno correspondente à linha selecionada na tabela
    def _obter_aluno_selecionado(self) -> Aluno | None:
        linha = self.tabela_alunos.currentRow()
        alunos = self.academia.alunos
        if linha < 0 or linha >= len(alunos):
            return None
        return alunos[linha]

    # Edita nome, data de nascimento e telefone do aluno selecionado na tabela
    def acao_editar_aluno(self):
        aluno = self._obter_aluno_selecionado()
        if aluno is None:
            QMessageBox.warning(self, "Atenção", "Selecione um aluno na tabela para editar.")
            return

        novo_nome = self.input_nome_aluno.text()
        novo_telefone = self.input_telefone.text()
        qdata = self.input_nascimento.date()
        nova_data_nasc = date(qdata.year(), qdata.month(), qdata.day())

        try:
            self.academia.editar_aluno(aluno, novo_nome, nova_data_nasc, novo_telefone)
            QMessageBox.information(self, "Sucesso", f"Dados de {aluno.nome} atualizados!")
            self.input_nome_aluno.clear()
            self.input_cpf_aluno.clear()
            self.input_telefone.clear()
            self.atualizar_tudo()
        except Exception as erro:
            QMessageBox.warning(self, "Erro ao Editar", str(erro))

    # Exclui o aluno selecionado (bloqueia automaticamente se houver contrato vigente)
    def acao_excluir_aluno(self):
        aluno = self._obter_aluno_selecionado()
        if aluno is None:
            QMessageBox.warning(self, "Atenção", "Selecione um aluno na tabela para excluir.")
            return

        try:
            nome_removido = aluno.nome
            self.academia.excluir_aluno(aluno)
            QMessageBox.information(self, "Sucesso", f"Aluno {nome_removido} removido!")
            self.input_nome_aluno.clear()
            self.input_cpf_aluno.clear()
            self.input_telefone.clear()
            self.atualizar_tudo()
        except Exception as erro:
            QMessageBox.warning(self, "Exclusão Não Permitida", str(erro))

    # ====================================================================================================================================================================================================
    # ABA 4: Relatórios Gerenciais

    # Monta a aba de relatórios (contratos a vencer, frequência por período e ocupação das aulas)
    def _criar_aba_relatorios(self) -> QWidget:
        aba = QWidget()
        layout = QVBoxLayout(aba)

        box_datas = QHBoxLayout()
        self.input_data_inicio = QDateEdit()
        self.input_data_inicio.setCalendarPopup(True)
        self.input_data_inicio.setDate(QDate.currentDate().addDays(-30))
        self.input_data_inicio.setDisplayFormat("dd/MM/yyyy")

        self.input_data_fim = QDateEdit()
        self.input_data_fim.setCalendarPopup(True)
        self.input_data_fim.setDate(QDate.currentDate())
        self.input_data_fim.setDisplayFormat("dd/MM/yyyy")

        box_datas.addWidget(QLabel("Período Frequência — De:"))
        box_datas.addWidget(self.input_data_inicio)
        box_datas.addWidget(QLabel("Até:"))
        box_datas.addWidget(self.input_data_fim)
        layout.addLayout(box_datas)

        box_botoes_rel = QHBoxLayout()
        self.btn_rel_contratos = QPushButton("Contratos a Vencer (7 dias)")
        self.btn_rel_contratos.clicked.connect(self.gerar_relatorio_contratos)

        self.btn_rel_frequencia = QPushButton("Frequência dos Alunos")
        self.btn_rel_frequencia.clicked.connect(self.gerar_relatorio_frequencia)

        self.btn_rel_ocupacao = QPushButton("Ocupação das Aulas")
        self.btn_rel_ocupacao.clicked.connect(self.gerar_relatorio_ocupacao)

        box_botoes_rel.addWidget(self.btn_rel_contratos)
        box_botoes_rel.addWidget(self.btn_rel_frequencia)
        box_botoes_rel.addWidget(self.btn_rel_ocupacao)
        layout.addLayout(box_botoes_rel)

        self.tabela_relatorios = QTableWidget(0, 4)
        self.tabela_relatorios.setHorizontalHeaderLabels(["Coluna 1", "Coluna 2", "Coluna 3", "Coluna 4"])
        self.tabela_relatorios.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.tabela_relatorios.setEditTriggers(QTableWidget.NoEditTriggers)
        layout.addWidget(self.tabela_relatorios)

        return aba

    # Exibe contratos que vencem nos próximos 7 dias
    def gerar_relatorio_contratos(self):
        contratos = self.academia.listar_contratos_a_vencer()
        self.tabela_relatorios.setColumnCount(4)
        self.tabela_relatorios.setHorizontalHeaderLabels(["Aluno", "CPF", "Plano", "Dias para Vencer"])
        self.tabela_relatorios.setRowCount(len(contratos))

        for row, contrato in enumerate(contratos):
            dias = contrato.dias_para_vencer(date.today())
            self.tabela_relatorios.setItem(row, 0, QTableWidgetItem(contrato.aluno.nome))
            self.tabela_relatorios.setItem(row, 1, QTableWidgetItem(contrato.aluno.cpf_formatado()))
            self.tabela_relatorios.setItem(row, 2, QTableWidgetItem(contrato.plano.nome))
            self.tabela_relatorios.setItem(row, 3, QTableWidgetItem(f"{dias} dia(s)"))

        if not contratos:
            QMessageBox.information(self, "Relatório", "Nenhum contrato vence nos próximos 7 dias.")

    # Exibe a quantidade de check-ins de cada aluno no período selecionado
    def gerar_relatorio_frequencia(self):
        q_ini = self.input_data_inicio.date()
        q_fim = self.input_data_fim.date()
        data_ini = date(q_ini.year(), q_ini.month(), q_ini.day())
        data_fim = date(q_fim.year(), q_fim.month(), q_fim.day())

        dados = self.academia.relatorio_frequencia(data_ini, data_fim)
        self.tabela_relatorios.setColumnCount(3)
        self.tabela_relatorios.setHorizontalHeaderLabels(["Aluno", "CPF", "Total de Check-ins"])
        self.tabela_relatorios.setRowCount(len(dados))

        for row, (aluno, total) in enumerate(dados):
            self.tabela_relatorios.setItem(row, 0, QTableWidgetItem(aluno.nome))
            self.tabela_relatorios.setItem(row, 1, QTableWidgetItem(aluno.cpf_formatado()))
            self.tabela_relatorios.setItem(row, 2, QTableWidgetItem(str(total)))

    # Exibe inscritos versus capacidade máxima de cada aula coletiva
    def gerar_relatorio_ocupacao(self):
        dados = self.academia.ocupacao_aulas()
        self.tabela_relatorios.setColumnCount(4)
        self.tabela_relatorios.setHorizontalHeaderLabels(["Modalidade", "Dia / Horário", "Inscritos", "Capacidade"])
        self.tabela_relatorios.setRowCount(len(dados))

        for row, (aula, inscritos, capacidade) in enumerate(dados):
            dia_hora = f"{aula.dia_semana.capitalize()} às {aula.horario.strftime('%H:%M')}"
            self.tabela_relatorios.setItem(row, 0, QTableWidgetItem(aula.modalidade))
            self.tabela_relatorios.setItem(row, 1, QTableWidgetItem(dia_hora))
            self.tabela_relatorios.setItem(row, 2, QTableWidgetItem(str(inscritos)))
            self.tabela_relatorios.setItem(row, 3, QTableWidgetItem(str(capacidade)))

    # ===============================================================================================================================================================================================
    # Atualização do painel:
  

    # Atualiza todas as listas da recepção sempre que entra um aluno, aula ou presença
    def atualizar_tudo(self):

        # Atualiza a lista de matriculados
        alunos = self.academia.alunos
        self.tabela_alunos.setRowCount(len(alunos))

        for row, aluno in enumerate(alunos):
            contrato = self.academia.buscar_contrato_vigente(aluno)
            nome_plano = contrato.plano.nome if contrato else "Sem contrato"
            valor_plano = f"R$ {contrato.plano.valor_total():.2f}" if contrato else "-"

            self.tabela_alunos.setItem(row, 0, QTableWidgetItem(aluno.nome))
            self.tabela_alunos.setItem(row, 1, QTableWidgetItem(aluno.cpf_formatado()))
            self.tabela_alunos.setItem(row, 2, QTableWidgetItem(aluno.telefone))
            self.tabela_alunos.setItem(row, 3, QTableWidgetItem(nome_plano))
            self.tabela_alunos.setItem(row, 4, QTableWidgetItem(valor_plano))

        # Atualiza a lotação das turmas no quadro de horários
        self.aba_aulas.atualizar()

        # Atualiza a lista de presenças confirmadas no dia
        self.aba_checkin.atualizar()
    