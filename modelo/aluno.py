from datetime import date
from modelo.excecoes import DadosInvalidosError

class Aluno:

    _nome: str
    _cpf: str
    _data_nascimento: date
    _telefone: str

    def __init__(self, nome: str, cpf: str, data_nascimento: date, telefone: str) -> None:
        self.nome = nome
        self.cpf = cpf
        self.data_nascimento = data_nascimento
        self.telefone = telefone

# nome
    @property
    def nome(self) -> str:
        return self._nome

    @nome.setter
    def nome(self, valor: str) -> None:
        valor = valor.strip()
        if not valor:
            raise DadosInvalidosError("O nome não pode ser vazio.")
        self._nome = valor

# cpf
    @property
    def cpf(self) -> str:
        return self._cpf
    
    @cpf.setter
    def cpf(self, valor: str) -> None:
        numeros = valor.replace(".", "").replace("-", "").replace(" ", "")
        if len(numeros) != 11 or not numeros.isdigit():
            raise DadosInvalidosError("O CPF deve ter 11 números.")
        self._cpf = numeros

    @property
    def cpf_formatado(self) -> str:
        digito = self._cpf
        return f"{digito[:3]}.{digito[3:6]}.{digito[6:9]}-{digito[9:]}"

# data de nascimento
    @property
    def data_nascimento(self) -> date:
        return self._data_nascimento

    @data_nascimento.setter
    def data_nascimento(self, valor: date) -> None:
        if not isinstance(valor, date):
            raise DadosInvalidosError("Data de nascimento inválida.")
        if valor > date.today():
            raise DadosInvalidosError("A data de nascimento é maior que a data atual.")
        self._data_nascimento = valor

# telefone
    @property
    def telefone(self) -> str:
        return self._telefone

    @telefone.setter
    def telefone(self, valor: str) -> None:
        numeros = valor.replace("(", "").replace(")", "").replace("-", "").replace(" ", "")
        if (len(numeros) != 10 and len(numeros) != 11) or not numeros.isdigit():
            raise DadosInvalidosError("Telefone inválido: informe DDD + número (10 ou 11 dígitos).")
        self._telefone = numeros

# metodos especiais
    def __str__(self) -> str:
        return f"{self._nome} (CPF: {self.cpf_formatado})"

    def __eq__(self, outro: object) -> bool:
        if not isinstance(outro, Aluno):
            return NotImplemented
        return self._cpf == outro._cpf