"""
Pacote ``clientes`` — CRUD de cadastro de clientes com TDD.

Exporta as classes e exceções principais para quem importar
o pacote diretamente.

Example:
    >>> from clientes import Cliente, ServicoClientes, RepositorioClientes
    >>> repo = RepositorioClientes()
    >>> svc = ServicoClientes(repo)
"""

from .cliente import Cliente
from .repositorio import RepositorioClientes
from .servico import ServicoClientes
from .excecoes import ClienteNaoEncontrado, CpfJaCadastrado, DadosInvalidos

__all__ = [
    "Cliente",
    "RepositorioClientes",
    "ServicoClientes",
    "ClienteNaoEncontrado",
    "CpfJaCadastrado",
    "DadosInvalidos",
]
