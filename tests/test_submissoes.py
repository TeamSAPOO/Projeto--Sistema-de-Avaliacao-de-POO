
import pytest
from datetime import datetime

from domain.submissoes import (
    StatusAssert,
    ResultadoAssert,
    Submissao,
    SubmissaoTeorica,
    SubmissaoPratica,
)


class QuestaoFake:
    """Questão simulada para testar as submissões sem depender de questoes.py."""

    def __init__(self):
        self.submissao_recebida = None

    def corrigir(self, submissao):
        self.submissao_recebida = submissao
        return True


# ==========================================
# TESTES DE RESULTADOASSERT
# ==========================================

def test_resultado_assert_passou():
    resultado = ResultadoAssert(
        numero=1,
        status=StatusAssert.PASSOU,
        mensagem="Teste passou."
    )

    assert resultado.numero == 1
    assert resultado.status == StatusAssert.PASSOU
    assert resultado.mensagem == "Teste passou."
    assert resultado.passou is True


def test_resultado_assert_falhou():
    resultado = ResultadoAssert(
        numero=2,
        status=StatusAssert.FALHOU,
        mensagem="Teste falhou."
    )

    assert resultado.passou is False


def test_resultado_assert_com_erro():
    resultado = ResultadoAssert(
        numero=3,
        status=StatusAssert.ERRO,
        mensagem="Erro de execução."
    )

    assert resultado.passou is False


# ==========================================
# TESTES DA CLASSE SUBMISSAO
# ==========================================

def test_submissao_e_abstrata():
    questao = QuestaoFake()

    with pytest.raises(TypeError):
        Submissao(questao)


def test_submissao_corrigir():
    questao = QuestaoFake()
    submissao = SubmissaoTeorica(
        questao=questao,
        alternativa_marcada="A"
    )

    resultado = submissao.corrigir()

    assert resultado is True
    assert questao.submissao_recebida is submissao


def test_submissao_hora_envio():
    questao = QuestaoFake()
    submissao = SubmissaoTeorica(
        questao=questao,
        alternativa_marcada="B"
    )

    agora = datetime.now()
    submissao.hora_envio = agora

    assert submissao.hora_envio == agora


def test_submissao_nota_inicial():
    questao = QuestaoFake()
    submissao = SubmissaoTeorica(
        questao=questao,
        alternativa_marcada="C"
    )

    assert submissao.nota_obtida == 0


# ==========================================
# TESTES DA SUBMISSAO TEORICA
# ==========================================

def test_submissao_teorica_resposta():
    questao = QuestaoFake()

    submissao = SubmissaoTeorica(
        questao=questao,
        alternativa_marcada="B"
    )

    assert submissao.resposta == "B"


def test_submissao_teorica_nota_personalizada():
    questao = QuestaoFake()

    submissao = SubmissaoTeorica(
        questao=questao,
        alternativa_marcada="D",
        nota_obtida=8.5
    )

    assert submissao.nota_obtida == 8.5


# ==========================================
# TESTES DA SUBMISSAO PRATICA
# ==========================================

def test_submissao_pratica_resposta():
    questao = QuestaoFake()
    codigo = "def soma(a, b):\n    return a + b"

    submissao = SubmissaoPratica(
        questao=questao,
        codigo_fonte=codigo
    )

    assert submissao.resposta == codigo


def test_submissao_pratica_inicializacao():
    questao = QuestaoFake()

    submissao = SubmissaoPratica(
        questao=questao,
        codigo_fonte="print('Olá')"
    )

    assert submissao.tentativas == 0
    assert submissao.resultados == []


def test_registrar_execucao():
    questao = QuestaoFake()
    submissao = SubmissaoPratica(
        questao=questao,
        codigo_fonte=""
    )

    resultados = [
        ResultadoAssert(
            numero=1,
            status=StatusAssert.PASSOU,
            mensagem="Teste passou."
        ),
        ResultadoAssert(
            numero=2,
            status=StatusAssert.FALHOU,
            mensagem="Teste falhou."
        )
    ]

    codigo = "def soma(a, b):\n    return a + b"

    submissao.registrar_execucao(codigo, resultados)

    assert submissao.codigo_fonte == codigo
    assert submissao.resultados == resultados
    assert submissao.tentativas == 1


def test_registrar_multiplas_execucoes():
    questao = QuestaoFake()
    submissao = SubmissaoPratica(
        questao=questao,
        codigo_fonte=""
    )

    submissao.registrar_execucao("print(1)", [])
    submissao.registrar_execucao("print(2)", [])
    submissao.registrar_execucao("print(3)", [])

    assert submissao.tentativas == 3
    assert submissao.codigo_fonte == "print(3)"
