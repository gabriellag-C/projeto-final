from dataclasses import dataclass
from datetime import datetime
from modelo.aluno import Aluno

@dataclass(frozen=True)
class CheckIn:
    aluno: Aluno
    data_hora: datetime

    def __str__(self) -> str:
        momento: str = self.data_hora.strftime("%d/%m/%Y %H:%M")
        return f"{momento} - {self.aluno.nome} - ({self.aluno.cpf_formatado()})"