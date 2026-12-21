#=============================================
#Esse código foi desenvolvido por: Miguel Macedo Ferreira
#Data: 2024-06-04
#A funcao do codigo e:O executor.py executa o código-fonte enviado pelo aluno e testa sua resposta por meio de asserts. 
# Ele identifica se cada teste passou, falhou ou gerou um erro, retornando um código de saída correspondente.
#=============================================

from enum import Enum
from abc import ABC, abstractmethod

#==============================================
# define os possíveis status de um teste assertivo, que podem ser "PASSOU", "FALHOU" ou "ERRO".
class StatusAssert(Enum): 
    PASSOU = "PASSOU"
    FALHOU = "FALHOU"
    ERRO = "ERRO"

#==============================================
# armazena o resultado de um teste assertivo, incluindo o número do teste, seu status e uma mensagem associada.
class ResultadoAssert:
    def __init__(self, numero, status, mensagem):
        self.numero = numero
        self.status = status
        self.mensagem = mensagem

    @property
    def passou(self):
        return self.status == StatusAssert.PASSOU

#==============================================
# representa uma submissão de um aluno a uma questão, armazenando a questão associada, a nota obtida e a hora de envio.
class Submissao(ABC):
    def __init__(self, questao, nota_obtida=0):
        self._questao = questao
        self.nota_obtida = nota_obtida
        self._hora_envio = None

    @property
    def hora_envio(self):
        return self._hora_envio

    @hora_envio.setter
    def hora_envio(self, valor):
        self._hora_envio = valor

    def corrigir(self):
        return self._questao.corrigir(self)

    @property
    @abstractmethod
    def resposta(self):
        pass

#==============================================
# representa uma submissão de uma questão teórica, armazenando a alternativa marcada pelo aluno.
class SubmissaoTeorica(Submissao):
    def __init__(self, questao, alternativa_marcada, nota_obtida=0):
        super().__init__(questao, nota_obtida)
        self.alternativa_marcada = alternativa_marcada

    @property
    def resposta(self):
        return self.alternativa_marcada

#==============================================
# representa uma submissão de uma questão prática, armazenando o código-fonte enviado pelo aluno.
class SubmissaoPratica(Submissao):
    def __init__(self, questao, codigo_fonte="", nota_obtida=0):
        super().__init__(questao, nota_obtida)
        self.codigo_fonte = codigo_fonte
        self.tentativas = 0
        self.resultados = []

    @property
    def resposta(self):
        return self.codigo_fonte

    def registrar_execucao(self, codigo, resultados):
        self.codigo_fonte = codigo
        self.resultados = resultados
        self.tentativas += 1
#==============================================