class Academia:
    def __init__(self) -> None:
        pass

def registrar_checking(self, cpf_aluno: str, data_hora: Optional[datetime] = None) -> CheckIn:
    aluno: Aluno = self.buscar_aluno_por_cpf(cpf_aluno)
    momento: datetime = data_hora or datetime.now()
    if self.obter_contato_vigente(aluno, momento.date()) is None:
        raise PlanoVencidoError(f"Check-in bloqueado: o aluno {aluno.nome} não possui plano vigente.")
     checkin: CheckIn = CheckIn(aluno=aluno, date_hora=momento)
    self._checkins.append(checkin)
    return checkin

def listar_checkins(sel) -> List[CheckIn]:
    return list(self._checkins) 