
import pytest

from domain.questoes import (
    Alternativa,
    Assert,
    QuestaoTeorica,
    QuestaoPratica,
)


def criar_questao_teorica():
    alternativas = [
        Alternativa(1, "Resposta correta", True),
        Alternativa(2, "Resposta incorreta", False),
    ]

    return QuestaoTeorica(
        1,
        "Qual é a resposta correta?",
        1.0,
        alternativas,
    )


def criar_questao_pratica():
    asserts = [
        Assert("Teste 1", "assert True"),
        Assert("Teste 2", "assert True"),
        Assert("Teste 3", "assert True"),
        Assert("Teste 4", "assert True"),
        Assert("Teste 5", "assert True"),
    ]

    return QuestaoPratica(
        2,
        "Implemente uma solução.",
        1.0,
        asserts,
    )


def test_questao_teorica_resposta_correta():
    questao = criar_questao_teorica()
    submissao = questao.criar_submissao(1)

    assert questao.corrigir(submissao) == 1.0


def test_questao_teorica_resposta_incorreta():
    questao = criar_questao_teorica()
    submissao = questao.criar_submissao(2)

    assert questao.corrigir(submissao) == 0


def test_questao_teorica_duas_alternativas_corretas():
    alternativas = [
        Alternativa(1, "Resposta 1", True),
        Alternativa(2, "Resposta 2", True),
    ]

    with pytest.raises(ValueError):
        QuestaoTeorica(1, "Pergunta", 1.0, alternativas)


def test_questao_pratica_com_quatro_asserts():
    asserts = [
        Assert("Teste 1", "assert True"),
        Assert("Teste 2", "assert True"),
        Assert("Teste 3", "assert True"),
        Assert("Teste 4", "assert True"),
    ]

    with pytest.raises(ValueError):
        QuestaoPratica(1, "Pergunta", 1.0, asserts)


def test_questao_pratica_tres_asserts_aprovados():
    questao = criar_questao_pratica()
    submissao = questao.criar_submissao("codigo")

    submissao.resultados = [True, True, True, False, False]

    assert questao.corrigir(submissao) == pytest.approx(0.6)


def test_assert_nao_pode_ser_alterado():
    teste = Assert("Descrição", "assert True")

    with pytest.raises(AttributeError):
        teste.descricao = "Nova descrição"
