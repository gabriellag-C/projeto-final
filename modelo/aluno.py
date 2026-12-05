from datetime import date
from modelo.excecoes import DadosInvalidosError

class Aluno:
    def __init__(self, nome: str, cpf: str, data_nascimento: date, telefone: str) -> None:
        self.nome = nome
        if not isinstance(cpf, str):
            raise DadosInvalidosError ("O tipo informado não é uma string.")
        numeros = cpf.replace(".", "").replace("-", "").replace(" ", "")
        if len(numeros) != 11 or not numeros.isdigit():
            raise DadosInvalidosError("O CPF deve ter 11 números.")
        self._cpf: str = numeros
        self.data_nascimento = data_nascimento
        self.telefone = telefone
        
    @property
    def nome(self) -> str:
        return self._nome

    @nome.setter
    def nome(self, valor: str) -> None:
        if not isinstance(valor, str):
            raise DadosInvalidosError ("O tipo informado não é uma string.")
        valor = valor.strip()
        if not valor:
            raise DadosInvalidosError("O nome não pode ser vazio.")
        self._nome: str = valor

    @property
    def cpf(self) -> str:
        return self._cpf 
    
    def cpf_formatado(self) -> str:
        digito = self._cpf
        return f"{digito[:3]}.{digito[3:6]}.{digito[6:9]}-{digito[9:]}"

    def __eq__ (self, outro: object)-> bool:
        if not isinstance(outro, Aluno):
            return NotImplemented
        return self.cpf == outro.cpf
    
    @property
    def data_nascimento(self) -> date:
        return self._data_nascimento

    @data_nascimento.setter
    def data_nascimento(self, valor: date) -> None:
        if not isinstance(valor, date):
            raise DadosInvalidosError ("O tipo informado não é um date")
        if valor > date.today():
            raise DadosInvalidosError("A data de nascimento é maior que a data atual.")
        self._data_nascimento: date = valor

    @property
    def telefone(self) -> str:
        return self._telefone
    
    @telefone.setter
    def telefone(self, valor: str) -> None:
        if not isinstance(valor, str):
            raise DadosInvalidosError ("O tipo informado não é uma string.")
        valor = valor.strip()
        if not valor:
            raise DadosInvalidosError ("O telefone não pode ser vazio.")
        
        numeros = valor.replace("(", "").replace(")", "").replace("-", "").replace(" ", "")
        
        if (len(numeros) != 10 and len(numeros) != 11) or not numeros.isdigit():
            raise DadosInvalidosError("Telefone inválido: informe DDD + número (10 ou 11 dígitos).")
        self._telefone: str = numeros

# metodos especiais
    def __str__(self) -> str:
        return f"{self._nome} (CPF: {self.cpf_formatado()})"