"""Erros das regras de negócio."""


class ErroDeDominio(Exception):
    """Erro base: todos os outros herdam dele."""


class CredenciaisInvalidas(ErroDeDominio):
    pass


class UsuarioBloqueado(ErroDeDominio):
    pass


class SessaoJaAtiva(ErroDeDominio):
    pass


class AcessoNegado(ErroDeDominio):
    pass


class NaoEncontrado(ErroDeDominio):
    pass


class ProvaEncerrada(ErroDeDominio):
    pass