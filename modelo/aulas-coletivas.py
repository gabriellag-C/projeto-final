from datetime import time

from .aluno import Aluno
from .excecoes import AulaLotadaError, DadosInvalidosError, InscricaoInvalidaError

class AulaColetiva:
    
    dias_Semana = ("Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado", "Domingo")
    
    def __init__(self, codigo: int, modalidade: str, instrutor: str,
                 dia_semana: str, horario: time, capacidade: int) -> None:
        self._codigo = codigo
        self._modalidade = self._texto(modalidade, "modalidade")
        self._instrutor = self._texto(instrutor, "instrutor")
        self._dia_semana = self._validar_dia(dia_semana)
        self._horario = horario
        self._capacidade = self._validar_capacidade(capacidade)
        self._inscritos: list[Aluno] = []
        
    @staticmethod
    def _texto(valor: str, campo: str) -> str:
        valor = valor.strip()
        if not valor:
            raise DadosInvalidosError(f"O campo {campo} não pode ficar vazio")
        
        return valor
    
    @classmethod
    def _validar_dia(cls, dia: str) -> str:
        dia = dia.strip().capitalize()
        
        if dia not in cls.dias_Semana:
            raise DadosInvalidosError(f"Dia da semana inválida: {dia}.")
        
        return dia
    
    def _validar_capacidade(self, capacidade: int) -> int:
        
        if capacidade < 1:
            raise DadosInvalidosError("Deve ter pelo menos 1 vaga")
        
        if capacidade < len (self._inscritos):
            raise DadosInvalidosError(f"A capacidade é menor que os inscritos ({len(self._inscritos)})")
        
        return capacidade
    
    