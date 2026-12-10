# SAPOO — Sistema de Avaliação de Programação Orientada a Objetos

Sistema web local desenvolvido em Python para criação, aplicação, correção automatizada e monitoramento de avaliações de Programação Orientada a Objetos (POO).

---

## Arquitetura e Modularização do Projeto

O projeto adota uma **arquitetura em camadas** com separação estrita entre o núcleo de Orientação a Objetos (`domain/`), serviços técnicos (`services/`), rotas HTTP (`api/`) e interface visual (`templates/` e `static/`).

### Estrutura de Diretórios

```text
projeto/
├── main.py                  # Ponto de entrada: cria app = FastAPI(), conecta routers e configura templates/static
│
├── domain/                  # Camada de Domínio (núcleo POO: regras de negócio, entidades, herança, mixins e Observer)
│   ├── mixins.py            # Mixins reutilizáveis (ex.: NotificavelMixin)
│   ├── usuarios.py          # Usuario, Aluno, Professor e Acessibilidade
│   ├── provas.py            # Prova, MaterialApoio e RegraSeguranca
│   ├── questoes.py          # Questao, QuestaoTeorica, QuestaoPratica e Submissao
│   └── realizacao.py        # RealizacaoProva e AlertaInfracao (padrão Observer)
│
├── services/                # Camada de Serviço (operações técnicas isoladas do domínio)
│   └── executor_codigo.py   # ExecutorCodigo (executa o código Python do aluno contra os casos de teste/asserts)
│
├── api/                     # Camada de Transporte HTTP (rotas REST do FastAPI via APIRouter)
│   ├── auth_routes.py       # POST /login, GET /usuarios/{id}/notificacoes
│   ├── provas_routes.py     # POST /provas, GET /provas
│   ├── questoes_routes.py   # POST /provas/{id}/questoes, POST /aluno/responder-teorica
│   ├── execucao_routes.py   # POST /aluno/testar-codigo, GET /questoes/{id}/asserts
│   └── monitor_routes.py    # POST /aluno/infracao, GET /professor/monitor/{prova_id}, POST /professor/feedback
│
├── templates/               # Camada Visual HTML (renderizada no servidor com Jinja2)
│   ├── login.html
│   ├── prof_criar_prova.html
│   ├── aluno_prova.html
│   └── prof_monitor.html
│
└── static/                  # Arquivos estáticos servidos diretamente ao navegador
    ├── style.css            # Estilização global e modo de alto contraste
    └── monitor_aluno.js     # Monitoramento antifraude no navegador (troca de aba e colagem)

