"""Hierarquia de exceções do domínio da Academia."""


class AcademiaError(Exception):
    """Exceção-base de todos os erros do projeto."""


class PlanoVencidoError(AcademiaError):
    """O aluno não possui plano vigente."""


class PlanoVigenteError(AcademiaError):
    """O aluno já possui um plano vigente e não pode contratar outro."""


class AulaLotadaError(AcademiaError):
    """A aula coletiva não tem mais vagas."""


class LimiteSemanalExcedidoError(AcademiaError):
    """O aluno excedeu o limite de aulas coletivas por semana do plano."""


class ConflitoDeHorarioError(AcademiaError):
    """O aluno já está inscrito em outra aula no mesmo dia e horário."""
    
class DadosInvalidosError(AcademiaError):
    """Dados informados Inválido"""
    
class InscricaoInvalidaError(AcademiaError):
    """Inscrição Inválida"""
