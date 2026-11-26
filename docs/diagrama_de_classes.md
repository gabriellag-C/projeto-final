# Diagrama de classes

![Diagrama de classes](img/diagrama_de_classes.png)

```mermaid
classDiagram
    class Plano {
        <<abstract>>
        +duracao_dias() int
        +desconto() float
        +limite_aulas_semanais() int|None
    }
    Plano <|-- PlanoMensal
    Plano <|-- PlanoTrimestral
    Plano <|-- PlanoAnual
    Contrato --> Aluno
    Contrato --> Plano
    Academia o-- Aluno
    Academia o-- AulaColetiva
    Academia *-- CheckIn
    AulaColetiva o-- Aluno
```

## Hierarquia de exceções
`AcademiaError` → `PlanoVencidoError`, `PlanoVigenteError`, `AulaLotadaError`, `LimiteSemanalExcedidoError`, `ConflitoDeHorarioError`
