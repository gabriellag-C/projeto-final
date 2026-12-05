class AcademiaError(Exception):
    """Exceção-base de todos os erros do projeto."""

class PlanoVencidoError(AcademiaError):
    """O aluno não possui plano vigente."""

class PlanoVigenteError(AcademiaError):
    """O aluno já possui um plano vigente e não pode contratar outro."""

class AulaLotadaError(AcademiaError):
    """A aula não tem mais vagas."""
    
class CapacidadeInformadaInvalidaError(AcademiaError):
    """A capacidade informada para a aula é inválida."""
    
class DadosAulaInvalidosError(AcademiaError):
    """Erros referentes a modalidade, instrutor e dia da semana"""

class LimiteSemanalExcedidoError(AcademiaError):
    """O aluno excedeu o limite de aulas coletivas por semana do plano."""

class ConflitoDeHorarioError(AcademiaError):
    """O aluno já está inscrito em outra aula no mesmo dia e horário."""
    
class DadosInvalidosError(AcademiaError):
    """Dados informados Inválido"""
    
class InscricaoInvalidaError(AcademiaError):
    """Inscrição Inválida"""

class InscricaoNaoEncontradaError(AcademiaError):
    """Inscrição não encontrada!"""

class AlunoComContratoVigenteError(AcademiaError):
    """O Aluno ainda possui contrato vigente"""
    
class CpfDuplicadoError(AcademiaError):
    """CPF já existe!"""
    
class AlunoNaoEncontradoError(AcademiaError):
    """Aluno não encontrado"""
    
class AulaNaoEncontradaError(AcademiaError):
    """Aula não encontrada na academia."""
    
class AulaJaCadastradaError(AcademiaError):
    """Aula já existe"""

class AulaComInscritosError(AcademiaError):
    """A aula possui alunos inscritos."""