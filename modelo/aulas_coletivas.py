from datetime import time
from modelo.aluno import Aluno
from modelo.excecoes import CapacidadeInformadaInvalidaError, AulaLotadaError, InscricaoNaoEncontradaError, DadosAulaInvalidosError


class AulaColetiva:
    DIAS_VALIDOS = (
    "segunda",
    "terça",
    "quarta",
    "quinta",
    "sexta",
    "sábado",
    "domingo"
    )
    def __init__(self, modalidade: str, instrutor: str,
                 dia_semana: str, horario: time, capacidade: int) -> None:
        self.modalidade = modalidade
        self.instrutor = instrutor
        self.dia_semana = dia_semana
        self.horario = horario
        self.capacidade = capacidade
        self._alunos_inscritos: list[Aluno] = []
        
    @property
    def capacidade(self) -> int:
        return self._capacidade
    
    @capacidade.setter
    def capacidade(self, valor: int) -> None:
        if valor > 0:
            self._capacidade = valor
        else:
            raise CapacidadeInformadaInvalidaError("A capacidade deve ser maior que 0!")
    
    @property
    def modalidade(self) -> str:
        return self._modalidade
    
    @modalidade.setter
    def modalidade(self, valor: str) -> None:
        valor = valor.strip()
        if  not valor:
            raise DadosAulaInvalidosError ("A modalidade não pode ser vazia")
        self._modalidade = valor
            
    @property
    def instrutor(self) -> str:
        return self._instrutor
    
    @instrutor.setter
    def instrutor(self, valor: str) -> None:
        valor = valor.strip()
        if not valor:
            raise DadosAulaInvalidosError ("O nome do instrutor não pode ser vazio")
        self._instrutor = valor
            
    @property
    def dia_semana(self) -> str:
        return self._dia_semana
    
    @dia_semana.setter
    def dia_semana(self, valor: str) -> None:
        valor = valor.strip().lower()
        if valor in self.DIAS_VALIDOS:
            self._dia_semana = valor
        else:
            raise DadosAulaInvalidosError ('Dia informado inválido!')
        
    @property
    def horario (self) -> time:
        return self._horario
    @horario.setter
    def horario(self, valor: time) -> None:
        self._horario = valor
        
    # Inscrição do aluno na aula coletiva
    def inscrever(self, aluno: Aluno) -> None:
        if aluno in self._alunos_inscritos:
            pass
        elif len(self._alunos_inscritos) >= self.capacidade:
            raise AulaLotadaError ("Aula lotada")
        else:
            self._alunos_inscritos.append(aluno)
    
    # Cancelar inscrição do aluno     
    def cancelar_inscricao(self, aluno: Aluno) -> None:
        if aluno not in self._alunos_inscritos:
            raise InscricaoNaoEncontradaError ("Aluno não está inscrito")
        else:
            self._alunos_inscritos.remove(aluno)
    
    # Quantidade de inscritos
    def quantidade_inscritos(self) -> int:
        return len(self._alunos_inscritos)
    
    # Vagas disponíveis
    def vagas_disponiveis(self) -> int:
        vagas = self._capacidade - self.quantidade_inscritos()
        return vagas
    