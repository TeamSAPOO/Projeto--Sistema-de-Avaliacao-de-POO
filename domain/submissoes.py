
class StatusAssert:
    pass


class ResultadoAssert:
    pass


class Submissao:
    pass


class SubmissaoTeorica(Submissao):

    def __init__(self, alternativa_marcada):
        self.alternativa_marcada = alternativa_marcada


class SubmissaoPratica(Submissao):

    def __init__(self, codigo):
        self.codigo = codigo
        self.resultados = []

