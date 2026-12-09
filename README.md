# Sistema de Gerenciamento de Academia

Sistema desktop para gerenciamento de uma academia, desenvolvido como projeto final da disciplina de Programação Orientada a Objetos. A aplicação permite controlar alunos, aulas coletivas, planos, contratos, inscrições, check-ins e relatórios de frequência e ocupação.
 
## Integrantes 
 - Camilla Priscilla Oliveira Dos Santos 
 - Clara Heloisa Cerqueira Fonseca 
 - Genileide Gabriella De Carvalho Ferreira
 - Kayo César Campos Santos
 
Disciplina: Programação Orientada a Objetos — TSI/IFRN 
Tema escolhido: Tema 2 - Academia
 
## Requisitos 
 - Python 3.10 ou superior 
 - Git
 - PySide6 
 - Sistema operacional em que foi testado: Windows 11
 
## Instalação 
 
1. Clone o repositório:
   ```bash
   git clone https://github.com
   cd projeto-final
   ```

2. Crie e ative o ambiente virtual:
   - **Windows (CMD/PowerShell):**
     ```cmd
     python -m venv .venv
     .venv\Scripts\activate
     ```
   - **Windows (Git Bash):**
     ```bash
     py -m venv .venv
     source .venv/bin/activate
     ```
   - **Linux/macOS:**
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```

3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

 
## Execução 
 
    python main.py 
 
## Funcionalidades 
 
| ID | Funcionalidade | Situação (completa / parcial) | 
| F1 | Gestão de alunos — incluir, editar e excluir alunos | Completa |
| F2 | Gestão de aulas coletivas — incluir, editar e excluir aulas | Completa |
| F3 | Contratação de planos — Mensal, Trimestral e Anual, com cálculo de valor e término | Completa |
| F4 | Inscrição e cancelamento em aulas, com validação das regras de negócio | Completa |
| F5 | Registro de check-in com validação de plano vigente | Completo |
| F6 | Relatórios de planos a vencer, frequência e ocupação das aulas | Completa |
 
## Regras de negócio implementadas

- Valor-base de R$ 120,00 por mês.
- Plano Mensal: 30 dias, sem desconto e limite de 2 aulas coletivas por semana.
- Plano Trimestral: 90 dias, desconto de 10% e limite de 4 aulas coletivas por semana.
- Plano Anual: 365 dias, desconto de 20% e sem limite semanal de aulas coletivas.
- O aluno não pode contratar outro plano enquanto possuir contrato vigente.
- A inscrição em aula exige plano vigente, vaga disponível, limite semanal não excedido e ausência de conflito de horário.
- O check-in é bloqueado quando não existe plano vigente.
- Os relatórios apresentam contratos próximos do vencimento, frequência e ocupação das aulas.


## Estrutura do projeto 
 
projeto-final/
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
├── modelo/
│   ├── __init__.py
│   ├── aluno.py
│   ├── academia.py
│   ├── aulas_coletivas.py
│   ├── check_in.py
│   ├── contrato.py
│   ├── plano.py
│   └── excecoes.py
├── interface/
│   ├── __init__.py
│   ├── janela_principal.py
│   ├── abas_aulas_checkin.py
│   └── abas_relatorios.py
└── docs/
    ├── casos_de_uso.md
    ├── diagrama_de_classes.md
    └── img/
        ├── Diagrama_casos_de_uso.png
        ├── Diagrama_de_classes.png
        ├── Diagrama_excecoes.png 
        └── tela_principal.png

O pacote modelo/ concentra as regras de negócio e não importa PySide6. A interface depende do modelo, mantendo a separação entre as regras do sistema e a camada gráfica.
 
## Documentação 
 - Casos de uso: docs/casos_de_uso.md 
 - Diagrama de classes e decisões de modelagem: docs/diagrama_de_classes.md 
 - Imagem do diagrama de classes: docs/img/Diagrama_de_classes.png
 - Hierarquia de exceções: docs/img/Diagrama_excecoes.png
## Capturas de tela 
 
![Tela principal](docs/img/tela_principal.png) 

## Decisões de modelagem 

O sistema utiliza Plano como classe abstrata, com as subclasses PlanoMensal, PlanoTrimestral e PlanoAnual. O comportamento específico de cada plano é definido por polimorfismo, por meio dos métodos duracao_dias(), desconto() e limite_aulas_semanais().

A classe Academia centraliza o gerenciamento dos alunos, aulas, contratos e registros de check-in.

Os relacionamentos principais do modelo são:

agregação entre Academia e Aluno;

agregação entre Academia e AulaColetiva;

composição entre Academia e CheckIn;

agregação entre AulaColetiva e Aluno;

associação entre Contrato, Aluno e Plano.

O modelo utiliza encapsulamento por meio de atributos protegidos, propriedades, setters e validação do estado dos objetos.

As exceções do domínio possuem AcademiaError como exceção-base e classes específicas para representar as diferentes situações de erro do sistema.

## Referências e uso de ferramentas 

O desenvolvimento foi realizado com base no enunciado do Projeto Final da disciplina de Programação Orientada a Objetos — TSI/IFRN.

Foram utilizadas ferramentas de apoio à programação e documentação durante o desenvolvimento do projeto, incluindo inteligência artificial generativa para orientação, revisão, explicação de conceitos, organização da documentação e apoio na análise do código.

Todo o código entregue é de responsabilidade da equipe e deve ser compreendido e explicado pelos integrantes.

## Limitações conhecidas 
- A persistência dos dados em banco de dados não faz parte da implementação atual.