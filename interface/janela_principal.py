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

        form.addRow("Nome Completo:", self.input_nome_aluno)
        form.addRow("CPF:", self.input_cpf_aluno)
        form.addRow("Data de Nascimento:", self.input_nascimento)
        form.addRow("Telefone:", self.input_telefone)
        form.addRow("Plano Contratado:", self.combo_plano)
        layout.addLayout(form)

        self.btn_cadastrar_aluno = QPushButton("Cadastrar Aluno e Gerar Contrato")
        self.btn_cadastrar_aluno.clicked.connect(self.acao_cadastrar_aluno)
        layout.addWidget(self.btn_cadastrar_aluno)

        self.tabela_alunos = QTableWidget(0, 5)
        self.tabela_alunos.setHorizontalHeaderLabels(["Nome", "CPF", "Telefone", "Plano", "Valor Total"])
        self.tabela_alunos.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.tabela_alunos.setEditTriggers(QTableWidget.NoEditTriggers)
        layout.addWidget(self.tabela_alunos)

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

            contrato = self.academia.contratar_plano(novo_aluno, plano)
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
    