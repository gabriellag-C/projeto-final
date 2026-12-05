# Casos de Uso — Sistema de Academia

Este documento descreve os principais casos de uso do Sistema de Academia, correspondentes às funcionalidades F1 a F6 definidas no projeto.

## Diagrama de casos de uso

```mermaid
flowchart LR
    U([Usuário da aplicação])

    U --> F1((F1 - Gestão de alunos))
    U --> F2((F2 - Gestão de aulas coletivas))
    U --> F3((F3 - Contratação de plano))
    U --> F4((F4 - Inscrição em aula))
    U --> F5((F5 - Check-in))
    U --> F6((F6 - Relatórios))
```

---

# F1 — Gestão de alunos

## Ator
Usuário da aplicação.

## Objetivo
Cadastrar, editar e excluir alunos, mantendo nome, CPF, data de nascimento e telefone.

## Pré-condições
- A aplicação deve estar em execução.
- Para editar ou excluir, o aluno deve estar cadastrado.

## Fluxo principal — Cadastro

1. O usuário informa nome, CPF, data de nascimento e telefone.
2. O sistema valida os dados informados.
3. O sistema verifica se o CPF já está cadastrado.
4. O sistema cria e armazena o aluno.
5. O cadastro é concluído.

## Fluxo principal — Edição

1. O usuário seleciona um aluno cadastrado.
2. Informa o novo nome, a nova data de nascimento e o novo telefone.
3. O sistema verifica se o aluno pertence à Academia.
4. O sistema atualiza os dados.
5. A edição é concluída.

## Fluxo principal — Exclusão

1. O usuário seleciona um aluno cadastrado.
2. O sistema verifica se o aluno possui contrato vigente.
3. Não havendo contrato vigente, o sistema remove o aluno.
4. A exclusão é concluída.

## Fluxos alternativos e de exceção

- Se o CPF informado já estiver cadastrado, o sistema lança `CpfDuplicadoError`.
- Se o aluno não estiver cadastrado, o sistema lança `AlunoNaoEncontradoError`.
- Se houver contrato vigente, o sistema lança `AlunoComContratoVigenteError`.
- Se os dados informados forem inválidos, o sistema lança `DadosInvalidosError`.

---

# F2 — Gestão de aulas coletivas

## Ator
Usuário da aplicação.

## Objetivo
Cadastrar, editar e excluir aulas coletivas, controlando modalidade, instrutor, dia, horário e capacidade.

## Pré-condições
- A aplicação deve estar em execução.
- Para editar ou excluir, a aula deve estar cadastrada.

## Fluxo principal — Cadastro

1. O usuário informa modalidade, instrutor, dia da semana, horário e capacidade.
2. O sistema valida os dados informados.
3. O sistema verifica se a aula já está cadastrada.
4. O sistema cadastra a aula.
5. O cadastro é concluído.

## Fluxo principal — Edição

1. O usuário seleciona uma aula cadastrada.
2. Informa os novos dados da aula.
3. O sistema verifica se a aula existe.
4. O sistema valida a nova capacidade em relação à quantidade de inscritos.
5. O sistema atualiza os dados.
6. A edição é concluída.

## Fluxo principal — Exclusão

1. O usuário seleciona uma aula cadastrada.
2. O sistema verifica se existem alunos inscritos.
3. Não havendo inscritos, o sistema remove a aula.
4. A exclusão é concluída.

## Fluxos alternativos e de exceção

- Se a aula já estiver cadastrada, o sistema lança `AulaJaCadastradaError`.
- Se a aula não estiver cadastrada, o sistema lança `AulaNaoEncontradaError`.
- Se a capacidade informada for inválida, o sistema lança `CapacidadeInformadaInvalidaError`.
- Se a aula possuir alunos inscritos, o sistema lança `AulaComInscritosError`.
- Se os dados da aula forem inválidos, o sistema lança `DadosAulaInvalidosError`.

---

# F3 — Contratação de plano

## Ator
Usuário da aplicação.

## Objetivo
Contratar um plano Mensal, Trimestral ou Anual para um aluno, calculando automaticamente o valor total e a data de término.

## Pré-condições
- O aluno deve estar cadastrado.
- Deve existir um plano disponível para contratação.

## Fluxo principal

1. O usuário seleciona um aluno.
2. Seleciona o plano Mensal, Trimestral ou Anual.
3. O sistema verifica se o aluno está cadastrado.
4. O sistema verifica se o aluno possui contrato vigente.
5. O sistema calcula o valor total conforme o tipo de plano.
6. O sistema calcula a data de término.
7. O sistema cria e armazena o contrato.
8. A contratação é concluída.

## Regras de negócio

- Plano Mensal: 30 dias, sem desconto e limite de 2 aulas coletivas por semana.
- Plano Trimestral: 90 dias, desconto de 10% e limite de 4 aulas coletivas por semana.
- Plano Anual: 365 dias, desconto de 20% e sem limite semanal de aulas coletivas.
- O valor total é calculado a partir do valor-base de R$ 120,00 por mês.

## Fluxos alternativos e de exceção

- Se o aluno não estiver cadastrado, o sistema lança `AlunoNaoEncontradoError`.
- Se o aluno já possuir contrato vigente, o sistema lança `PlanoVigenteError`.

---

# F4 — Inscrição em aula

## Ator
Usuário da aplicação.

## Objetivo
Inscrever ou cancelar a inscrição de um aluno em uma aula coletiva, respeitando as regras do plano e da aula.

## Pré-condições
- O aluno deve estar cadastrado.
- A aula deve estar cadastrada.

## Fluxo principal — Inscrição

1. O usuário seleciona um aluno e uma aula.
2. O sistema verifica se o aluno está cadastrado.
3. O sistema verifica se a aula está cadastrada.
4. O sistema verifica se o aluno possui plano vigente.
5. O sistema verifica o limite semanal permitido pelo plano.
6. O sistema verifica a disponibilidade de vaga.
7. O sistema verifica se existe outra aula do aluno no mesmo dia e horário.
8. O sistema registra a inscrição.

## Fluxo principal — Cancelamento

1. O usuário seleciona um aluno e uma aula.
2. O sistema verifica se o aluno está cadastrado.
3. O sistema verifica se a aula está cadastrada.
4. O sistema cancela a inscrição.
5. A operação é concluída.

## Fluxos alternativos e de exceção

- Se o aluno não estiver cadastrado, o sistema lança `AlunoNaoEncontradoError`.
- Se a aula não estiver cadastrada, o sistema lança `AulaNaoEncontradaError`.
- Se o plano não estiver vigente, o sistema lança `PlanoVencidoError`.
- Se o limite semanal for excedido, o sistema lança `LimiteSemanalExcedidoError`.
- Se a aula estiver lotada, o sistema lança `AulaLotadaError`.
- Se houver outra aula no mesmo dia e horário, o sistema lança `ConflitoDeHorarioError`.
- Se o aluno não estiver inscrito ao tentar cancelar, o sistema lança `InscricaoNaoEncontradaError`.

---

# F5 — Check-in

## Ator
Usuário da aplicação.

## Objetivo
Registrar a entrada de um aluno na academia com data e hora, permitindo o registro somente quando houver plano vigente.

## Pré-condições
- O aluno deve estar cadastrado.

## Fluxo principal

1. O usuário seleciona o aluno.
2. O sistema verifica se o aluno está cadastrado.
3. O sistema obtém a data e hora do check-in ou utiliza o momento atual.
4. O sistema verifica se existe contrato vigente na data do check-in.
5. O sistema cria o registro de `CheckIn`.
6. O sistema armazena o registro.
7. O check-in é concluído.

## Fluxos alternativos e de exceção

- Se o aluno não estiver cadastrado, o sistema lança `AlunoNaoEncontradoError`.
- Se o aluno não possuir plano vigente na data do check-in, o sistema lança `PlanoVencidoError`.

---

# F6 — Relatórios

## Ator
Usuário da aplicação.

## Objetivo
Consultar informações sobre contratos próximos do vencimento, frequência dos alunos e ocupação das aulas.

## Pré-condições
- A aplicação deve estar em execução.
- Devem existir dados cadastrados para os relatórios correspondentes.

## Fluxo principal — Planos a vencer

1. O usuário solicita o relatório.
2. O sistema utiliza a data de referência informada ou a data atual.
3. O sistema percorre os contratos cadastrados.
4. O sistema seleciona os contratos que vencem entre a data de referência e os próximos 7 dias.
5. O sistema apresenta os contratos encontrados.

## Fluxo principal — Frequência

1. O usuário informa a data inicial e a data final.
2. O sistema percorre os alunos cadastrados.
3. O sistema contabiliza os check-ins de cada aluno dentro do período.
4. O sistema apresenta a quantidade de check-ins de cada aluno.

## Fluxo principal — Ocupação das aulas

1. O usuário solicita o relatório de ocupação.
2. O sistema percorre as aulas cadastradas.
3. O sistema obtém a quantidade de inscritos de cada aula.
4. O sistema obtém a capacidade de cada aula.
5. O sistema apresenta a ocupação no formato inscritos/capacidade.

## Fluxos alternativos

- Caso não existam contratos dentro dos próximos 7 dias, o relatório de planos a vencer retorna uma lista vazia.
- Caso um aluno não possua check-ins no período consultado, sua frequência é apresentada como zero.
- Caso uma aula não possua inscritos, sua ocupação é apresentada com zero inscritos.