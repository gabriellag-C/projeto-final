from datetime import date, time, datetime
from modelo.aluno import Aluno
from modelo.plano import Plano
from modelo.check_in import CheckIn
from modelo.contrato import Contrato
from modelo.aulas_coletivas import AulaColetiva
from modelo.excecoes import (CpfDuplicadoError, 
    AlunoNaoEncontradoError, AlunoComContratoVigenteError, 
    PlanoVigenteError, PlanoVencidoError, LimiteSemanalExcedidoError, 
    ConflitoDeHorarioError, AulaNaoEncontradaError, AulaJaCadastradaError,
    AulaComInscritosError, CapacidadeInformadaInvalidaError)
class Academia:
    def __init__(self) -> None:
        self._alunos: list[Aluno] = []
        self._aulas: list[AulaColetiva] = []
        self._checkins: list[CheckIn] = []
        self._contratos: list[Contrato] = []
    
    @property
    def alunos(self) -> list[Aluno]:
        return list(self._alunos)
    
    @property
    def aulas(self) -> list[AulaColetiva]:
        return list(self._aulas)
    
    @property
    def checkins(self) -> list[CheckIn]:
        return list(self._checkins)
    
    @property
    def contratos(self) -> list[Contrato]:
        return list(self._contratos)
    
    def cadastrar_aluno(self, aluno: Aluno) -> None:
        for aluno_cadastrado in self._alunos:
            if aluno_cadastrado.cpf == aluno.cpf:
                raise CpfDuplicadoError("CPF já existe!")
        self._alunos.append (aluno)
            
    
    def editar_aluno(self, aluno: Aluno, novo_nome: str, 
                     nova_data_nascimento: date, novo_telefone: str ) -> None:
        if not any(aluno is aluno_cadastrado for aluno_cadastrado in self._alunos):
            raise AlunoNaoEncontradoError("Aluno não cadastrado")
        aluno.nome = novo_nome
        aluno.data_nascimento = nova_data_nascimento
        aluno.telefone = novo_telefone 
    
    def excluir_aluno(self, aluno: Aluno) -> None:
        if not any(aluno is aluno_cadastrado for aluno_cadastrado in self._alunos):
            raise AlunoNaoEncontradoError("Aluno não está cadastrado!")
        for contrato in self._contratos:
            if contrato.aluno.cpf == aluno.cpf:
                if contrato.vigente(date.today()):
                    raise AlunoComContratoVigenteError("O aluno está com contrato vigente.")               
        indice_encontrado = None
        for i, item in enumerate(self._alunos):
            if item is aluno:
                indice_encontrado = i
                break
        if indice_encontrado is not None:
            self._alunos.pop(indice_encontrado)
     
    def contratar_plano(self,aluno: Aluno, plano: Plano, inicio: date | None = None)-> Contrato:
        if not any(aluno is aluno_cadastrado for aluno_cadastrado in self._alunos):
            raise AlunoNaoEncontradoError("Aluno não cadastrado")
        for contrato in self._contratos:
            if contrato.aluno.cpf == aluno.cpf:
                if contrato.vigente(date.today()):
                    raise PlanoVigenteError ("Já possui contrato vigente")
        data_inicio = inicio or date.today()
        novo_contrato = Contrato(aluno, plano, inicio=data_inicio)
        self._contratos.append(novo_contrato)
        return novo_contrato
    
    def buscar_contrato_vigente(self, aluno: Aluno) -> Contrato | None:
        if not any(aluno is aluno_cadastrado for aluno_cadastrado in self._alunos):
            raise AlunoNaoEncontradoError("Aluno não cadastrado")
        for contrato in self._contratos:
            if contrato.aluno.cpf == aluno.cpf:
                if contrato.vigente(date.today()):
                    return contrato
        return None
    
    def quantidade_aulas_semanais(self,aluno: Aluno) -> int:
        contador = 0
        for aula in self._aulas:
            if aula.aluno_inscrito(aluno):
                contador += 1
        return contador
    
    def pode_inscrever_em_aula(self, aluno: Aluno) -> bool:
        contrato = self.buscar_contrato_vigente(aluno)
        if not contrato:
            raise PlanoVencidoError("Não possui contrato")
        limite = contrato.plano.limite_aulas_semanais()
        if limite is None:
            return True
        limite_semanal = self.quantidade_aulas_semanais(aluno)
        if limite_semanal >= limite:
            raise LimiteSemanalExcedidoError("Limite de aulas atingido")
        return True
    
    def inscrever_em_aula(self, aluno: Aluno, aula: AulaColetiva) -> None:
        if not any(aluno is aluno_cadastrado for aluno_cadastrado in self._alunos):
            raise AlunoNaoEncontradoError("Aluno não cadastrado")
        if not any(aula is aula_cadastrada for aula_cadastrada in self._aulas):
            raise AulaNaoEncontradaError("Aula não encontrada")
        self.pode_inscrever_em_aula(aluno)
        for aula_cadastrada in self._aulas:
            if (aula_cadastrada.aluno_inscrito(aluno) 
                and aula_cadastrada is not aula 
                and aula_cadastrada.dia_semana == aula.dia_semana 
                and aula_cadastrada.horario == aula.horario):
                raise ConflitoDeHorarioError("Conflito de horário")
        aula.inscrever(aluno)
    
    def cadastrar_aula(self, aula: AulaColetiva) -> None:
        if aula in self._aulas:
            raise AulaJaCadastradaError("Aula já cadastrada!")
        self._aulas.append(aula)
    
    def editar_aula(self,aula: AulaColetiva, nova_modalidade: str, 
                    novo_instrutor: str,
                    novo_dia_semana: str, novo_horario: time, 
                    nova_capacidade: int) -> None:
        if not any(aula is aula_cadastrada for aula_cadastrada in self._aulas):
            raise AulaNaoEncontradaError("Aula não encontrada")
        if nova_capacidade < aula.quantidade_inscritos():
            raise CapacidadeInformadaInvalidaError ("Nova Capacidade invalida")
        aula.modalidade = nova_modalidade
        aula.instrutor = novo_instrutor
        aula.dia_semana = novo_dia_semana
        aula.horario = novo_horario
        aula.capacidade = nova_capacidade
        
    def excluir_aula(self, aula: AulaColetiva) -> None:
        if not any(aula is aula_cadastrada for aula_cadastrada in self._aulas):
            raise AulaNaoEncontradaError("Aula não encontrada.")
        if aula.quantidade_inscritos() > 0:
            raise AulaComInscritosError("A aula possui aluno inscrito.")
        indice_encontrado = None
        for i, item in enumerate(self._aulas):
            if item is aula:
                indice_encontrado = i
                break
        if indice_encontrado is not None:
            self._aulas.pop(indice_encontrado)
    
    def cancelar_inscricao(self, aluno:Aluno, aula: AulaColetiva) -> None:
        if not any(aluno is aluno_cadastrado for aluno_cadastrado in self._alunos):
            raise AlunoNaoEncontradoError("Aluno não cadastrado")
        if not any(aula is aula_cadastrada for aula_cadastrada in self._aulas):
            raise AulaNaoEncontradaError("Aula não encontrada")
        aula.cancelar_inscricao(aluno)
        
    
    def registrar_checkin(self, aluno: Aluno,
                          data_hora: datetime | None = None) -> CheckIn:
        if not any(aluno is aluno_cadastrado for aluno_cadastrado in self._alunos):
            raise AlunoNaoEncontradoError("Aluno não cadastrado")
        momento: datetime = data_hora or datetime.now()
        for contrato in self._contratos:
            if contrato.aluno.cpf == aluno.cpf:
                if contrato.vigente(momento.date()):
                    checkin = CheckIn(aluno, momento)
                    self._checkins.append(checkin)
                    return checkin
        raise PlanoVencidoError("Aluno não possui plano vigente para esta data.")
    
    # Retorna uma copia da lista de _checkins
    def listar_checkins(self) -> list[CheckIn]:
        return list(self._checkins)
    
    # Relatório dias a vencer
    def listar_contratos_a_vencer (self, 
                        data_referencia: date | None = None) -> list[Contrato]:
        if data_referencia is None:
            data_referencia = date.today()
        contratos_encontrados: list[Contrato] = []
        for contrato in self._contratos:
            dias = contrato.dias_para_vencer(data_referencia)
            if 0 <= dias <= 7:
                contratos_encontrados.append(contrato)
        return contratos_encontrados
    
    #Relatório - Frenquência dos _alunos
    def relatorio_frequencia(self, data_inicio: date, 
                            data_fim: date) -> list[tuple[Aluno, int]]:
        frequencia: list[tuple[Aluno, int]] = []
        for aluno in self._alunos:
            contador = 0
            for checkin in self._checkins:
                data_checkin = checkin.data_hora.date()
                if (checkin.aluno is aluno and 
                data_inicio <= data_checkin <= data_fim):
                    contador += 1
            frequencia.append((aluno, contador))
        return frequencia
    
    #Relatório - Ocupação das _aulas
    def ocupacao_aulas (self) -> list[tuple[AulaColetiva, int, int]]:
        resultados: list[tuple[AulaColetiva, int, int]] = []
        for aula in self._aulas:
            quantidade = aula.quantidade_inscritos()
            capacidade = aula.capacidade
            resultados.append((aula, quantidade,capacidade))
        return resultados            
                