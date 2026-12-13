"""Contratos: dizem QUAIS métodos existem, sem dizer como funcionam."""
from abc import ABC, abstractmethod


class ExecutorBase(ABC):
    @abstractmethod
    def executar(self, codigo, asserts, timeout):
        """Roda o código do aluno contra cada assert."""


class Repositorio(ABC):
    @abstractmethod
    def proximo_id(self):
        """Devolve um id novo."""

    @abstractmethod
    def salvar(self, item):
        """Guarda um objeto que tenha o atributo id."""

    @abstractmethod
    def obter(self, id):
        """Devolve o objeto com esse id."""

    @abstractmethod
    def listar(self):
        """Devolve todos os objetos."""

    @abstractmethod
    def remover(self, id):
        """Apaga o objeto com esse id."""