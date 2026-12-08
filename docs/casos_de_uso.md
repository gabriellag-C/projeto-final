# Casos de Uso — Sistema de Academia

Este documento descreve os casos de uso correspondentes às seis funcionalidades obrigatórias do Tema 2 — Academia (F1 a F6). Os fluxos foram redigidos de acordo com as operações e validações existentes no modelo.

# F1 — Gestão de alunos

## Ator
Usuário da aplicação.

## Objetivo
Cadastrar, editar e excluir alunos, mantendo nome, CPF, data de nascimento e telefone.

## Pré-condições
- A aplicação está em execução.
- Para editar ou excluir, o aluno deve estar cadastrado na Academia.

## Fluxo principal — Cadastro
1. O usuário informa nome, CPF, data de nascimento e telefone.
2. O sistema valida o nome e os tipos dos dados recebidos. O CPF é normalizado e deve conter 11 dígitos; o telefone é normalizado e deve conter 10 ou 11 dígitos.
3. O sistema cria o objeto `Aluno` e verifica se já existe aluno cadastrado com o mesmo CPF.
4. Se não houver CPF duplicado, a Academia armazena o aluno.
5. O cadastro é concluído.

## Fluxo principal — Edição
1. O usuário seleciona um aluno cadastrado.
2. Informa o novo nome, a nova data de nascimento e o novo telefone.
3. O sistema verifica se a instância do aluno está cadastrada na Academia.
4. O sistema atualiza os três dados informados por meio das propriedades do aluno.
5. A edição é concluída.

**Observação:** o método de edição atual não altera o CPF do aluno.

## Fluxo principal — Exclusão
1. O usuário seleciona um aluno cadastrado.
2. O sistema verifica se a instância do aluno está cadastrada.
3. O sistema verifica se o aluno possui algum contrato vigente na data atual.
4. Se não houver contrato vigente, a Academia remove o aluno da lista de alunos cadastrados.
5. A exclusão é concluída.

## Fluxos alternativos e de exceção
- Se o CPF já estiver cadastrado, o sistema lança `CpfDuplicadoError`.
- Se o aluno não estiver cadastrado, o sistema lança `AlunoNaoEncontradoError`.
- Se houver contrato vigente no momento da exclusão, o sistema lança `AlunoComContratoVigenteError`.
- Se nome, CPF, data de nascimento ou telefone forem inválidos, o objeto `Aluno` lança `DadosInvalidosError`.

---

# F2 — Gestão de aulas coletivas

## Ator
Usuário da aplicação.

## Objetivo
Cadastrar, editar e excluir aulas coletivas, controlando modalidade, instrutor, dia da semana, horário e capacidade.

## Pré-condições
- A aplicação está em execução.
- Para editar ou excluir, a aula deve estar cadastrada na Academia.

## Fluxo principal — Cadastro
1. O usuário informa modalidade, instrutor, dia da semana, horário e capacidade.
2. O sistema cria o objeto `AulaColetiva`, validando os dados por meio de suas propriedades.
3. A Academia verifica se já existe uma aula considerada igual pelo método `__eq__`.
4. Se não houver aula igual cadastrada, a Academia armazena a nova aula.
5. O cadastro é concluído.

## Fluxo principal — Edição
1. O usuário seleciona uma aula cadastrada.
2. Informa os novos dados da aula.
3. O sistema verifica se a instância da aula está cadastrada na Academia.
4. O sistema verifica se a nova capacidade não é inferior à quantidade atual de alunos inscritos.
5. O sistema atualiza modalidade, instrutor, dia da semana, horário e capacidade.
6. A edição é concluída.

## Fluxo principal — Exclusão
1. O usuário seleciona uma aula cadastrada.
2. O sistema verifica se a instância da aula está cadastrada na Academia.
3. O sistema consulta a quantidade de alunos inscritos.
4. Se não houver inscritos, a Academia remove a aula da lista de aulas cadastradas.
5. A exclusão é concluída.

## Fluxos alternativos e de exceção
- Se já existir uma aula considerada igual, o sistema lança `AulaJaCadastradaError`.
- Se a aula não estiver cadastrada, o sistema lança `AulaNaoEncontradaError`.
- Se modalidade, instrutor ou dia da semana forem inválidos, o sistema lança `DadosAulaInvalidosError`.
- Se o horário informado não for um objeto `datetime.time`, o sistema lança `DadosAulaInvalidosError`.
- Se a capacidade for menor ou igual a zero, ou menor que a quantidade de inscritos, o sistema lança `CapacidadeInformadaInvalidaError`.
- Se a aula possuir alunos inscritos ao tentar excluí-la, o sistema lança `AulaComInscritosError`.

---

# F3 — Contratação de plano

## Ator
Usuário da aplicação.

## Objetivo
Associar um plano Mensal, Trimestral ou Anual a um aluno, calculando o valor total e a data de término do contrato.

## Pré-condições
- O aluno deve estar cadastrado na Academia.
- Deve ser selecionado um dos tipos de plano disponíveis: Mensal, Trimestral ou Anual.

## Fluxo principal
1. O usuário seleciona um aluno cadastrado.
2. Seleciona o tipo de plano: Mensal, Trimestral ou Anual.
3. A Academia verifica se o aluno está cadastrado.
4. A Academia verifica se o aluno já possui contrato vigente na data atual.
5. Não havendo contrato vigente, o usuário informa ou seleciona a data de início do novo contrato.
6. O objeto `Contrato` calcula a data de término com base na duração do plano.
7. O objeto `Contrato` calcula o valor total com base no valor mensal de R$ 120,00, na quantidade de meses e no desconto do plano.
8. A Academia armazena o contrato.
9. A contratação é concluída.

## Regras de negócio
- **Plano Mensal:** duração de 30 dias, sem desconto e limite de 2 aulas coletivas por semana.
- **Plano Trimestral:** duração de 90 dias, desconto de 10% e limite de 4 aulas coletivas por semana.
- **Plano Anual:** duração de 365 dias, desconto de 20% e sem limite semanal de aulas coletivas.
- O contrato é considerado vigente entre a data de início e a data de término, inclusive.
- O aluno não pode contratar outro plano enquanto possuir contrato vigente.

## Fluxos alternativos e de exceção
- Se o aluno não estiver cadastrado, o sistema lança `AlunoNaoEncontradoError`.
- Se o aluno já possuir contrato vigente, o sistema lança `PlanoVigenteError`.
- Se os argumentos usados para criar o contrato não forem instâncias válidas de `Aluno` e `Plano`, ou se a data de início não for uma data, o construtor de `Contrato` lança `DadosInvalidosError`.

---

# F4 — Inscrição e cancelamento em aula

## Ator
Usuário da aplicação.

## Objetivo
Inscrever um aluno em uma aula coletiva ou cancelar uma inscrição existente, respeitando as regras do plano e da aula.

## Pré-condições
- O aluno deve estar cadastrado na Academia.
- A aula deve estar cadastrada na Academia.

## Fluxo principal — Inscrição
1. O usuário seleciona um aluno e uma aula coletiva.
2. A Academia verifica se a instância do aluno está cadastrada.
3. A Academia verifica se a instância da aula está cadastrada.
4. O sistema procura um contrato vigente para o aluno.
5. O sistema verifica se o limite semanal de aulas permitido pelo plano foi atingido.
6. O sistema verifica se o aluno já está inscrito em outra aula no mesmo dia e horário.
7. A aula verifica se há vaga disponível e registra a inscrição.
8. A inscrição é concluída.

## Fluxo principal — Cancelamento
1. O usuário seleciona o aluno e a aula da qual deseja cancelar a inscrição.
2. A Academia verifica se o aluno está cadastrado.
3. A Academia verifica se a aula está cadastrada.
4. A aula verifica se o aluno está inscrito.
5. Se estiver inscrito, a aula remove o aluno da lista de inscritos.
6. O cancelamento é concluído.

## Fluxos alternativos e de exceção
- Se o aluno não estiver cadastrado, o sistema lança `AlunoNaoEncontradoError`.
- Se a aula não estiver cadastrada, o sistema lança `AulaNaoEncontradaError`.
- Se não houver contrato vigente, o sistema lança `PlanoVencidoError`.
- Se o limite semanal do plano tiver sido atingido, o sistema lança `LimiteSemanalExcedidoError`.
- Se o aluno já estiver inscrito em outra aula no mesmo dia e horário, o sistema lança `ConflitoDeHorarioError`.
- Se a aula estiver lotada, o sistema lança `AulaLotadaError`.
- Se o aluno já estiver inscrito na mesma aula, o método `inscrever` não adiciona uma inscrição duplicada.
- Se o aluno não estiver inscrito na aula ao tentar cancelar, o sistema lança `InscricaoNaoEncontradaError`.

---

# F5 — Check-in

## Ator
Usuário da aplicação.

## Objetivo
Registrar a entrada de um aluno na academia, armazenando a data e a hora e permitindo o registro somente quando houver contrato vigente na data do check-in.

## Pré-condições
- O aluno deve estar cadastrado na Academia.

## Fluxo principal
1. O usuário seleciona um aluno.
2. A Academia verifica se a instância do aluno está cadastrada.
3. O sistema recebe a data e a hora informadas ou utiliza o momento atual, caso não seja informado um horário.
4. A Academia verifica se existe contrato do aluno vigente na data do check-in.
5. Se houver contrato vigente, a Academia cria um objeto `CheckIn`.
6. A Academia armazena o registro.
7. O check-in é concluído.

## Fluxos alternativos e de exceção
- Se o aluno não estiver cadastrado, o sistema lança `AlunoNaoEncontradoError`.
- Se não houver contrato vigente na data do check-in, o sistema lança `PlanoVencidoError`.

---

# F6 — Relatórios

## Ator
Usuário da aplicação.

## Objetivo
Consultar contratos próximos do vencimento, a frequência dos alunos em um período e a ocupação das aulas coletivas.

## Pré-condições
- A aplicação deve estar em execução.
- Não é obrigatório haver registros para todos os relatórios: quando não houver dados correspondentes, os métodos retornam listas vazias ou frequências/ocupações iguais a zero, conforme o relatório.

## Fluxo principal — Planos a vencer
1. O usuário solicita o relatório de contratos próximos do vencimento.
2. O sistema utiliza a data de referência informada ou, se não houver, a data atual.
3. A Academia percorre os contratos cadastrados.
4. O sistema seleciona os contratos cujo vencimento esteja entre a data de referência e os sete dias seguintes, incluindo os dois limites.
5. A Academia retorna a lista de contratos encontrados.

## Fluxo principal — Frequência dos alunos
1. O usuário informa a data inicial e a data final do período.
2. A Academia percorre os alunos cadastrados.
3. Para cada aluno, a Academia conta os check-ins cuja data esteja dentro do período informado, considerando as datas inicial e final.
4. A Academia retorna cada aluno acompanhado da quantidade de check-ins. Alunos sem check-ins no período aparecem com quantidade zero.

## Fluxo principal — Ocupação das aulas
1. O usuário solicita o relatório de ocupação das aulas.
2. A Academia percorre as aulas cadastradas.
3. Para cada aula, o sistema obtém a quantidade de alunos inscritos e a capacidade total.
4. A Academia retorna cada aula acompanhada da quantidade de inscritos e da capacidade, permitindo apresentar a ocupação no formato `inscritos/capacidade`.

## Fluxos alternativos
- Se não houver contratos vencendo nos próximos sete dias, o relatório de planos a vencer retorna uma lista vazia.
- Se um aluno não possuir check-ins no período, sua frequência é retornada como zero.
- Se uma aula não possuir alunos inscritos, sua ocupação é retornada com zero inscritos.
- Se não houver alunos ou aulas cadastradas, os respectivos relatórios retornam listas vazias.
- Se a data inicial for posterior à data final, o sistema informa que o período é inválido e não gera o relatório.
