
from infrastructure.executor_codigo import ExecutorCodigo
from domain.questoes import Assert
from domain.submissoes import StatusAssert


executor = ExecutorCodigo()

# 1. Teste de aprovação
def test_assert_passou():
    codigo = """
def soma(a, b):
    return a + b
"""

    asserts = [
        Assert("assert soma(2, 3) == 5")
    ]

    resultados = executor.executar(codigo, asserts, timeout=5)

    assert resultados[0].status == StatusAssert.PASSOU
    print("Teste 1: PASSOU")


# 2. Teste de reprovação
def test_assert_falhou():
    codigo = """
def soma(a, b):
    return a + b
"""

    asserts = [
        Assert("assert soma(2, 3) == 10")
    ]

    resultados = executor.executar(codigo, asserts, timeout=5)

    assert resultados[0].status == StatusAssert.FALHOU
    print("Teste 2: PASSOU")


# 3. Teste de erro no código
def test_erro_execucao():
    codigo = """
def soma(a, b):
    return a / 0
"""

    asserts = [
        Assert("assert soma(2, 3) == 5")
    ]

    resultados = executor.executar(codigo, asserts, timeout=5)

    assert resultados[0].status == StatusAssert.ERRO
    print("Teste 3: PASSOU")


# 4. Teste de tempo esgotado
def test_timeout():
    codigo = """
while True:
    pass
"""

    asserts = [
        Assert("assert True")
    ]

    resultados = executor.executar(codigo, asserts, timeout=2)

    assert resultados[0].status == StatusAssert.ERRO
    assert resultados[0].mensagem == "Tempo esgotado."
    print("Teste 4: PASSOU")
