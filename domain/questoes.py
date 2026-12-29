
from abc import ABC, abstractmethod
from dataclasses import dataclass


class Alternativa:

    def __init__(self, id, texto, correta=False):
        self.id = id
        self.texto = texto
        self.correta = correta


@dataclass(frozen=True)
class Assert:
    descricao: str
    codigo: str


class Questao(ABC):

    def __init__(self, id, enunciado, pontos):
        if pontos <= 0:
            raise ValueError("Os pontos devem ser maiores que zero.")

        self.id = id
        self.enunciado = enunciado
        self.pontos = pontos

    @property
    @abstractmethod
    def tipo(self):
        pass

    @abstractmethod
    def corrigir(self, submissao):
        pass

    @abstractmethod
    def criar_submissao(self, resposta):
        pass


class QuestaoTeorica(Questao):

    def __init__(self, id, enunciado, pontos, alternativas):
        super().__init__(id, enunciado, pontos)

        if len(alternativas) < 2:
            raise ValueError("A questão deve ter pelo menos duas alternativas.")

        corretas = 0

        for alternativa in alternativas:
            if alternativa.correta:
                corretas += 1

        if corretas != 1:
            raise ValueError("A questão deve ter exatamente uma alternativa correta.")

        self.alternativas = alternativas

    @property
    def tipo(self):
        return "teorica"

    def obter_alternativa(self, id):
        for alternativa in self.alternativas:
            if alternativa.id == id:
                return alternativa

        raise ValueError("Alternativa não encontrada.")

    def corrigir(self, submissao):
        alternativa = self.obter_alternativa(submissao.alternativa_marcada)

        if alternativa.correta:
            return self.pontos

        return 0

    def criar_submissao(self, resposta):
        from domain.submissoes import SubmissaoTeorica

        return SubmissaoTeorica(resposta)


class QuestaoPratica(Questao):

    def __init__(self, id, enunciado, pontos, asserts):
        super().__init__(id, enunciado, pontos)

        if len(asserts) != 5:
            raise ValueError("A questão prática deve ter exatamente cinco asserts.")

        self.asserts = asserts
        self.pontos_por_assert = pontos / 5

    @property
    def tipo(self):
        return "pratica"

    def corrigir(self, submissao):
        pontos_obtidos = 0

        for resultado in submissao.resultados:
            if resultado:
                pontos_obtidos += self.pontos_por_assert

        return pontos_obtidos

    def criar_submissao(self, resposta):
        from domain.submissoes import SubmissaoPratica

        return SubmissaoPratica(resposta)

