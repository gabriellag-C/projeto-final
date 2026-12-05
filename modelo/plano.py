from abc import ABC, abstractmethod

VALOR_BASE: float = 120.00

class Plano (ABC):
    def __init__(self, nome: str, meses: int) -> None:
        self._nome: str = nome
        self._meses: int = meses
    
    @property
    def nome (self) -> str:
        return self._nome
    
    @property
    def meses (self) -> int:
        return self._meses
        
    @abstractmethod
    def duracao_dias(self) -> int:
        pass
    
    @abstractmethod
    def desconto(self) -> float:
        pass
    
    @abstractmethod
    def limite_aulas_semanais(self) -> int | None:
        pass
     
    def valor_total(self) -> float:
        return VALOR_BASE * self._meses * (1 - self.desconto())
    
    def __str__ (self) -> str:
        return f"Plano {self._nome}"
        
class PlanoMensal(Plano):
    def __init__(self) -> None:
        super().__init__("Mensal", 1)

    def duracao_dias(self) -> int:
        return 30
    
    def desconto(self) -> float:
        return 0.0
    
    def limite_aulas_semanais(self) -> int:
        return 2
    
    
class PlanoTrimestral(Plano):
    def __init__(self) -> None:
        super().__init__("Trimestral", 3)
        
    def duracao_dias(self) -> int:
        return 90
    
    def desconto(self) -> float:
        return 0.10
    
    def limite_aulas_semanais(self) -> int | None:
        return 4

class PlanoAnual(Plano):
    def __init__(self) -> None:
        super().__init__("Anual", 12)
        
    def duracao_dias(self) -> int:
        return 365
    
    def desconto(self) -> float:
        return 0.20
    
    def limite_aulas_semanais(self) -> int | None:
        return None