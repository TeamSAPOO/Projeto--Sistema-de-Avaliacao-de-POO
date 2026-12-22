#=============================================
#Esse código foi desenvolvido por: Miguel Macedo Ferreira  
#Data: 2024-06-04
#A funcao do codigo e:O executor.py executa o código-fonte enviado pelo aluno e testa sua resposta por meio de asserts. 
# Ele identifica se cada teste passou, falhou ou gerou um erro, retornando um código de saída correspondente.
#=============================================

import subprocess
import tempfile
import sys
import secrets
from pathlib import Path

from domain.interfaces import ExecutorBase
from domain.submissoes import ResultadoAssert, StatusAssert


class ExecutorCodigo(ExecutorBase):

    def executar(self, codigo, asserts, timeout):
        resultados = []

        with tempfile.TemporaryDirectory() as pasta:
            pasta = Path(pasta)

            # Salva o código do aluno
            (pasta / "resposta.py").write_text(
                codigo,
                encoding="utf-8"
            )

            # Cria o executor temporário
            script = '''
import sys

try:
    escopo = {"__name__": "resposta"}
    exec(open("resposta.py", encoding="utf-8").read(), escopo)
    exec(sys.argv[1], escopo)

except AssertionError:
    sys.exit(3)

except BaseException as erro:
    print(f"{type(erro).__name__}: {erro}", file=sys.stderr)
    sys.exit(4)

print(sys.argv[2])
'''

            (pasta / "executor.py").write_text(
                script,
                encoding="utf-8"
            )

            # Executa cada assert individualmente
            for numero, teste in enumerate(asserts, start=1):
                senha = secrets.token_hex(8)

                try:
                    processo = subprocess.run(
                        [
                            sys.executable,
                            "-I",
                            "-X",
                            "utf8",
                            "executor.py",
                            teste.codigo,
                            senha
                        ],
                        cwd=pasta,
                        capture_output=True,
                        text=True,
                        encoding="utf-8",
                        timeout=timeout
                    )

                    if (
                        processo.returncode == 0
                        and senha in processo.stdout.splitlines()
                    ):
                        status = StatusAssert.PASSOU
                        mensagem = "Teste passou."

                    elif processo.returncode == 3:
                        status = StatusAssert.FALHOU
                        mensagem = "Teste falhou."

                    else:
                        status = StatusAssert.ERRO
                        linhas = processo.stderr.strip().splitlines()

                        mensagem = (
                            linhas[-1] if linhas
                            else f"Erro na execução: código {processo.returncode}"
                        )

                except subprocess.TimeoutExpired:
                    status = StatusAssert.ERRO
                    mensagem = "Tempo esgotado."

                resultados.append(
                    ResultadoAssert(
                        numero=numero,
                        status=status,
                        mensagem=mensagem
                    )
                )

        return resultados
