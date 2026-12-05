# Diagrama de Classes — Sistema de Academia

Diagrama de classes do modelo do sistema de academia, contemplando as classes de domínio, herança, associações, agregações, composição e hierarquia de exceções.

```mermaid
classDiagram

    class Academia {
        -_alunos: list~Aluno~
        -_aulas: list~AulaColetiva~
        -_checkins: list~CheckIn~
        -_contratos: list~Contrato~
        +cadastrar_aluno(aluno: Aluno) void
        +editar_aluno(aluno: Aluno, novo_nome: str, nova_data_nascimento: date, novo_telefone: str) void
        +excluir_aluno(aluno: Aluno) void
        +contratar_plano(aluno: Aluno, plano: Plano) Contrato
        +buscar_contrato_vigente(aluno: Aluno) Contrato
        +inscrever_em_aula(aluno: Aluno, aula: AulaColetiva) void
        +cancelar_inscricao(aluno: Aluno, aula: AulaColetiva) void
        +cadastrar_aula(aula: AulaColetiva) void
        +editar_aula(aula: AulaColetiva, nova_modalidade: str, novo_instrutor: str, novo_dia_semana: str, novo_horario: time, nova_capacidade: int) void
        +excluir_aula(aula: AulaColetiva) void
        +registrar_checkin(aluno: Aluno, data_hora: datetime) CheckIn
        +listar_checkins() list~CheckIn~
        +listar_contratos_a_vencer(data_referencia: date) list~Contrato~
        +relatorio_frequencia(data_inicio: date, data_fim: date) list
        +ocupacao_aulas() list
    }

    class Aluno {
        -_nome: str
        -_cpf: str
        -_data_nascimento: date
        -_telefone: str
        +cpf_formatado() str
        +__eq__(outro: object) bool
    }

    class Plano {
        <<abstract>>
        -_nome: str
        -_meses: int
        +duracao_dias() int
        +desconto() float
        +limite_aulas_semanais() int
        +valor_total() float
        +__str__() str
    }

    class PlanoMensal {
        +duracao_dias() int
        +desconto() float
        +limite_aulas_semanais() int
    }

    class PlanoTrimestral {
        +duracao_dias() int
        +desconto() float
        +limite_aulas_semanais() int
    }

    class PlanoAnual {
        +duracao_dias() int
        +desconto() float
        +limite_aulas_semanais() int
    }

    class Contrato {
        -_aluno: Aluno
        -_plano: Plano
        -_inicio: date
        -_fim: date
        -_valor_total: float
        +vigente(data: date) bool
        +dias_para_vencer(data: date) int
        +__str__() str
    }

    class AulaColetiva {
        -_modalidade: str
        -_instrutor: str
        -_dia_semana: str
        -_horario: time
        -_capacidade: int
        -_alunos_inscritos: list~Aluno~
        +inscrever(aluno: Aluno) void
        +cancelar_inscricao(aluno: Aluno) void
        +quantidade_inscritos() int
        +vagas_disponiveis() int
        +aluno_inscrito(aluno: Aluno) bool
        +__eq__(outro: object) bool
    }

    class CheckIn {
        <<dataclass frozen>>
        +aluno: Aluno
        +data_hora: datetime
        +__str__() str
    }

    class AcademiaError {
        <<exception>>
    }

    class PlanoVencidoError {
        <<exception>>
    }

    class PlanoVigenteError {
        <<exception>>
    }

    class AulaLotadaError {
        <<exception>>
    }

    class LimiteSemanalExcedidoError {
        <<exception>>
    }

    class ConflitoDeHorarioError {
        <<exception>>
    }

    class CapacidadeInformadaInvalidaError {
        <<exception>>
    }

    class DadosAulaInvalidosError {
        <<exception>>
    }

    class DadosInvalidosError {
        <<exception>>
    }

    class InscricaoInvalidaError {
        <<exception>>
    }

    class InscricaoNaoEncontradaError {
        <<exception>>
    }

    class AlunoComContratoVigenteError {
        <<exception>>
    }

    class CpfDuplicadoError {
        <<exception>>
    }

    class AlunoNaoEncontradoError {
        <<exception>>
    }

    class AulaNaoEncontradaError {
        <<exception>>
    }

    class AulaJaCadastradaError {
        <<exception>>
    }

    class AulaComInscritosError {
        <<exception>>
    }


    Academia "1" o-- "0..*" Aluno : agrega
    Academia "1" o-- "0..*" AulaColetiva : agrega
    Academia "1" *-- "0..*" CheckIn : compõe
    Academia "1" o-- "0..*" Contrato : mantém

    AulaColetiva "1" o-- "0..*" Aluno : inscrições

    Contrato "*" --> "1" Aluno : pertence a
    Contrato "*" --> "1" Plano : utiliza

    CheckIn "*" --> "1" Aluno : registra

    Plano <|-- PlanoMensal
    Plano <|-- PlanoTrimestral
    Plano <|-- PlanoAnual

    AcademiaError <|-- PlanoVencidoError
    AcademiaError <|-- PlanoVigenteError
    AcademiaError <|-- AulaLotadaError
    AcademiaError <|-- LimiteSemanalExcedidoError
    AcademiaError <|-- ConflitoDeHorarioError
    AcademiaError <|-- CapacidadeInformadaInvalidaError
    AcademiaError <|-- DadosAulaInvalidosError
    AcademiaError <|-- DadosInvalidosError
    AcademiaError <|-- InscricaoInvalidaError
    AcademiaError <|-- InscricaoNaoEncontradaError
    AcademiaError <|-- AlunoComContratoVigenteError
    AcademiaError <|-- CpfDuplicadoError
    AcademiaError <|-- AlunoNaoEncontradoError
    AcademiaError <|-- AulaNaoEncontradaError
    AcademiaError <|-- AulaJaCadastradaError
    AcademiaError <|-- AulaComInscritosError
```

## Relacionamentos principais

- **Academia–Aluno:** agregação. A Academia mantém os alunos cadastrados, mas o objeto `Aluno` existe independentemente dela.
- **Academia–AulaColetiva:** agregação. A Academia administra as aulas coletivas, mas elas são objetos independentes.
- **Academia–CheckIn:** composição. Os registros de `CheckIn` são criados e mantidos pela Academia.
- **Academia–Contrato:** a Academia mantém os contratos cadastrados.
- **AulaColetiva–Aluno:** agregação, representando os alunos inscritos na aula.
- **Contrato–Aluno:** associação; cada contrato está vinculado a um aluno.
- **Contrato–Plano:** associação; cada contrato utiliza um plano.
- **CheckIn–Aluno:** associação; cada registro de check-in identifica um aluno.
- **Plano–PlanoMensal/PlanoTrimestral/PlanoAnual:** herança, com `Plano` como classe abstrata.
- **AcademiaError e derivadas:** hierarquia própria de exceções do domínio.

## Observação

O diagrama deve permanecer sincronizado com o código entregue. Alterações posteriores nas classes, atributos ou relacionamentos devem ser refletidas neste documento.