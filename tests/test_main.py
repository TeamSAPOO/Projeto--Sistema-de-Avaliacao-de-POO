from main import app


def test_aplicacao_existe():
    assert app.title == "SAPOO"
