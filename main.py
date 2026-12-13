from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles

from api import (auth_routes, execucao_routes, monitor_routes,
                 provas_routes, questoes_routes, realizacao_routes)
from domain import excecoes

# Qual número HTTP cada erro das regras vira (os outros viram 400)
STATUS = {
    excecoes.CredenciaisInvalidas: 401,
    excecoes.UsuarioBloqueado: 403,
    excecoes.AcessoNegado: 403,
    excecoes.NaoEncontrado: 404,
    excecoes.SessaoJaAtiva: 409,
    excecoes.ProvaEncerrada: 409,
}

app = FastAPI(title="SAPOO")
app.mount("/static", StaticFiles(directory="static"), name="static")

for modulo in (auth_routes, execucao_routes, monitor_routes,
               provas_routes, questoes_routes, realizacao_routes):
    app.include_router(modulo.router)


@app.exception_handler(excecoes.ErroDeDominio)
def tratar_erro(request: Request, erro: excecoes.ErroDeDominio):
    """Transforma um erro das regras em uma resposta HTTP."""
    codigo = STATUS.get(type(erro), 400)
    return JSONResponse(status_code=codigo, content={"erro": str(erro)})