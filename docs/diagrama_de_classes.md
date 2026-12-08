# Diagrama de Classes — Sistema de Academia

Este documento apresenta as classes do modelo do Sistema de Academia, seus principais atributos e métodos, a herança dos planos, os relacionamentos com multiplicidades e a hierarquia de exceções. A representação foi alinhada à implementação atual do pacote `modelo/`.

## Diagrama

```mermaid
classDiagram
    direction TB

    class Academia {
        #_alunos: list~Aluno~
        #_aulas: list~AulaColetiva~
        #_checkins: list~CheckIn~
        #_contratos: list~Contrato~
        +alunos: list~Aluno~
        +aulas: list~AulaColetiva~
        +checkins: list~CheckIn~
        +contratos: list~Contrato~
        +cadastrar_aluno(aluno: Aluno) None
        +editar_aluno(aluno: Aluno, novo_nome: str, nova_data_nascimento: date, novo_telefone: str) None
        +excluir_aluno(aluno: Aluno) None
        +contratar_plano(aluno: Aluno, plano: Plano, inicio: date) Contrato
        +buscar_contrato_vigente(aluno: Aluno) Contrato | None
        +quantidade_aulas_semanais(aluno: Aluno) int
        +pode_inscrever_em_aula(aluno: Aluno) bool
        +cadastrar_aula(aula: AulaColetiva) None
        +editar_aula(aula: AulaColetiva, nova_modalidade: str, novo_instrutor: str, novo_dia_semana: str, novo_horario: time, nova_capacidade: int) None
        +excluir_aula(aula: AulaColetiva) None
        +inscrever_em_aula(aluno: Aluno, aula: AulaColetiva) None
        +cancelar_inscricao(aluno: Aluno, aula: AulaColetiva) None
        +registrar_checkin(aluno: Aluno, data_hora: datetime opcional) CheckIn
        +listar_checkins() list~CheckIn~
        +listar_contratos_a_vencer(data_referencia: date opcional) list~Contrato~
        +relatorio_frequencia(data_inicio: date, data_fim: date) list~tuple~Aluno, int~~
        +ocupacao_aulas() list~tuple~AulaColetiva, int, int~~
    }

    class Aluno {
        #_nome: str
        #_cpf: str
        #_data_nascimento: date
        #_telefone: str
        +nome: str
        +cpf: str
        +data_nascimento: date
        +telefone: str
        +cpf_formatado() str
        +__str__() str
        +__eq__(outro: object) bool
    }

    class Plano {
        <<abstract>>
        #_nome: str
        #_meses: int
        +nome: str
        +meses: int
        +duracao_dias() int
        +desconto() float
        +limite_aulas_semanais() int | None
        +valor_total() float
        +__str__() str
    }

    class PlanoMensal {
        +duracao_dias() int
        +desconto() float
        +limite_aulas_semanais() int | None
    }

    class PlanoTrimestral {
        +duracao_dias() int
        +desconto() float
        +limite_aulas_semanais() int | None
    }

    class PlanoAnual {
        +duracao_dias() int
        +desconto() float
        +limite_aulas_semanais() int | None
    }

    class Contrato {
        #_aluno: Aluno
        #_plano: Plano
        #_inicio: date
        #_fim: date
        #_valor_total: float
        +aluno: Aluno
        +plano: Plano
        +inicio: date
        +fim: date
        +valor_total: float
        +vigente(data: date) bool
        +dias_para_vencer(data: date) int
        +__str__() str
    }

    class AulaColetiva {
        +DIAS_VALIDOS: tuple~str~$
        #_modalidade: str
        #_instrutor: str
        #_dia_semana: str
        #_horario: time
        #_capacidade: int
        #_alunos_inscritos: list~Aluno~
        +modalidade: str
        +instrutor: str
        +dia_semana: str
        +horario: time
        +capacidade: int
        +inscrever(aluno: Aluno) None
        +cancelar_inscricao(aluno: Aluno) None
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
    class CapacidadeInformadaInvalidaError {
        <<exception>>
    }
    class DadosAulaInvalidosError {
        <<exception>>
    }
    class LimiteSemanalExcedidoError {
        <<exception>>
    }
    class ConflitoDeHorarioError {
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

    Academia "1" o-- "0..*" Aluno : agrega alunos
    Academia "1" o-- "0..*" AulaColetiva : agrega aulas
    Academia "1" *-- "0..*" CheckIn : compõe check-ins
    Academia "1" --> "0..*" Contrato : mantém contratos

    AulaColetiva "0..*" o-- "0..*" Aluno : alunos inscritos
    Contrato "0..*" --> "1" Aluno : associa aluno
    Contrato "0..*" --> "1" Plano : utiliza plano
    CheckIn "0..*" --> "1" Aluno : identifica aluno

    Plano <|-- PlanoMensal
    Plano <|-- PlanoTrimestral
    Plano <|-- PlanoAnual

    AcademiaError <|-- PlanoVencidoError
    AcademiaError <|-- PlanoVigenteError
    AcademiaError <|-- AulaLotadaError
    AcademiaError <|-- CapacidadeInformadaInvalidaError
    AcademiaError <|-- DadosAulaInvalidosError
    AcademiaError <|-- LimiteSemanalExcedidoError
    AcademiaError <|-- ConflitoDeHorarioError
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

- **Academia–Aluno — agregação:** a Academia mantém uma coleção de alunos cadastrados. Os objetos `Aluno` são criados independentemente da coleção da Academia.
- **Academia–AulaColetiva — agregação:** a Academia mantém uma coleção de aulas coletivas, cujos objetos são criados independentemente da coleção.
- **Academia–CheckIn — composição:** a Academia cria e armazena os registros de `CheckIn` por meio de `registrar_checkin`.
- **Academia–Contrato — associação de gerenciamento:** a Academia mantém uma coleção de contratos e os cria por meio de `contratar_plano`.
- **AulaColetiva–Aluno — agregação:** a aula mantém uma lista de alunos inscritos; os alunos existem independentemente das aulas.
- **Contrato–Aluno — associação:** cada contrato referencia um aluno.
- **Contrato–Plano — associação:** cada contrato referencia um plano.
- **CheckIn–Aluno — associação:** cada check-in referencia o aluno cuja entrada foi registrada.
- **Plano–PlanoMensal/PlanoTrimestral/PlanoAnual — herança:** as três classes concretas especializam a classe abstrata `Plano`.
- **AcademiaError e exceções derivadas — herança:** as exceções específicas do domínio herdam da exceção-base `AcademiaError`.

## Convenções de representação

- `+` indica membro público.
- `#` indica atributo protegido por convenção. Em Python, o prefixo `_` sinaliza que o atributo é de uso interno da classe.
- `o--` representa agregação.
- `*--` representa composição.
- `-->` representa associação direcionada.
- `<|--` representa herança.

## Observações de correspondência com o código

- As propriedades `alunos`, `aulas`, `checkins` e `contratos` representam acessos públicos às coleções; cada uma retorna uma cópia da lista interna.
- `cpf_formatado` é um método, e por isso aparece com parênteses na classe `Aluno`.
- `limite_aulas_semanais` pode retornar um inteiro ou `None`, conforme o tipo de plano.
- A composição de `CheckIn` está representada conforme a modelagem esperada para o Tema Academia e o método `Academia.registrar_checkin`.
- A classe `InscricaoInvalidaError` aparece porque está declarada no módulo de exceções, embora não seja lançada pelos métodos da versão atual do modelo.
- O diagrama deve ser atualizado sempre que as classes, assinaturas ou relacionamentos do código forem alterados.
