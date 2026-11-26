from datetime import date, timedelta

from .aluno import Aluno
from .plano import Plano

class Contrato:
    def __init__(self, aluno: Aluno, plano: Plano, inicio: date) -> None:
        self._aluno: Aluno = aluno
        self._plano: Plano = plano
        self._inicio: date = inicio
        self._fim: date = inicio + timedelta(days=plano.duracao_dias() - 1)
        self._valor_total: float = plano.valor_total()
        
    @property
    def aluno(self) -> Aluno:
        return self._aluno
    
    @property
    def plano(self) -> Plano:
        return self._plano
    
    @property
    def inicio(self) -> date:
        return self._inicio
    
    @property
    def fim(self) -> date:
        return self._fim
    
    @property
    def valor_total(self) -> float:
        return self._valor_total
    
    def vigente(self, data: date) -> bool:
        return self._inicio <= data <= self._fim
    
    def dias_para_vencer(self, data: date) -> int:
        return (self._fim - data).days
    
    def __str__(self) -> str:
        return (f"{self._plano} de {self._aluno.mome}: "
                f"{self._inicio: %d%m%Y} a {self._fim: %d%m%Y} "
                f"Valor total: R${self._valor_total:.2f}")