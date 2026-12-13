# SAPOO — Sistema de Avaliação de POO

Sistema para aplicar provas teóricas e práticas de Programação Orientada a Objetos. Projeto 2 da disciplina ES0008 (UFCA).

## Modelo conceitual

O SAPOO modela a aplicação de uma prova. Os conceitos principais são:

- **Usuários:** `Professor` e `Aluno` herdam de `Usuario` e ganham login (`AutenticavelMixin`) e avisos (`NotificavelMixin`). O `Aluno` tem uma `Acessibilidade` (tempo extra, leitor de tela e alto contraste).
- **Prova:** pode ser teórica ou prática. É composta por questões, materiais de apoio e uma regra de segurança, e tem um professor como autor.
- **Questão:** teórica (alternativas, com uma correta) ou prática (5 asserts).
- **Realização da prova:** é a tentativa de um aluno em uma prova. Guarda as respostas (`Submissao`) e os alertas de infração, e é dela que saem o tempo e a nota.
- **Submissão:** a resposta de um aluno a uma questão. Na teórica é a alternativa marcada; na prática é o código e o resultado de cada assert.

```mermaid
classDiagram
    class AutenticavelMixin {
        <<mixin>>
    }
    class NotificavelMixin {
        <<mixin>>
    }
    class Usuario {
        <<abstract>>
    }
    class Prova {
        <<abstract>>
    }
    class Questao {
        <<abstract>>
    }
    class Submissao {
        <<abstract>>
    }

    Usuario <|-- Professor
    Usuario <|-- Aluno
    AutenticavelMixin <|-- Professor
    AutenticavelMixin <|-- Aluno
    NotificavelMixin <|-- Professor
    NotificavelMixin <|-- Aluno
    Aluno "1" *-- "1" Acessibilidade

    Prova <|-- ProvaTeorica
    Prova <|-- ProvaPratica
    Prova "1" *-- "0..*" Questao
    Prova "1" *-- "0..*" MaterialApoio
    Prova "1" *-- "1" RegraSeguranca
    Prova "0..*" --> "1" Professor : autor

    Questao <|-- QuestaoTeorica
    Questao <|-- QuestaoPratica
    QuestaoTeorica "1" *-- "2..*" Alternativa
    QuestaoPratica "1" *-- "5" Assert

    RealizacaoProva "0..*" o-- "1" Aluno
    RealizacaoProva "0..*" o-- "1" Prova
    RealizacaoProva "1" *-- "0..*" Submissao
    RealizacaoProva "1" *-- "0..*" AlertaInfracao
    RealizacaoProva "1" o-- "0..*" NotificavelMixin : observadores

    Submissao <|-- SubmissaoTeorica
    Submissao <|-- SubmissaoPratica
    SubmissaoPratica "1" *-- "0..*" ResultadoAssert
    Submissao "0..*" --> "1" Questao
    Questao ..> Submissao : cria
```

Como ler: seta com triângulo vazio é herança; losango cheio é composição (a parte deixa de existir junto com o todo); losango vazio é agregação (os objetos existem de forma independente); seta tracejada é dependência.

## Diagrama de classes (UML)

O modelo conceitual acima mostra só os conceitos e as relações. O diagrama de classes detalha cada classe com atributos e métodos (clique na imagem para ampliar):

[![Diagrama de classes do domínio](docs/diagramas/SAPOO_Diagrama_UML.png)](docs/diagramas/SAPOO_Diagrama_UML.png)

O diagrama de classes foi dividido em dois para que cada um fique legível. O de cima mostra o **domínio**, isto é, as classes que representam a prova. O [segundo diagrama](docs/diagramas/SAPOO_Diagrama_UML_Servicos_Excecoes.png) mostra o que dá suporte a elas: os serviços, o repositório, o executor de código, o carregador de provas e as exceções. Essa divisão segue a das camadas da arquitetura e evita misturar as regras da prova com detalhes técnicos. Todos os diagramas ficam na pasta [`docs/diagramas`](docs/diagramas).

## Arquitetura

O projeto é dividido em quatro camadas (`api`, `application`, `domain` e `infrastructure`), e cada uma só pode depender das permitidas pela regra de dependência. O documento [`docs/ARQUITETURA.md`](docs/ARQUITETURA.md) explica a estrutura de pastas, o motivo de cada arquivo e o fluxo entre as camadas.
