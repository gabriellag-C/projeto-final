from dataclasses import dataclass
from datetime import datetime
from modelo.aluno import Aluno

@dataclass(frozen=True)
class CheckIn:
        aluno: Aluno
        data_hora: datetime

        def __str__(self) -> str:
            return (f"data e hora: {self.data_hora.strftime('%d/%m/%Y %H:%M')} - " 
                    f"Nome: {self.aluno.nome} com o cpf: {self.aluno.cpf_formatado()}")
        
        