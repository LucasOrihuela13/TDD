"""
Repositório de clientes — armazenamento em memória.

Em um projeto real isso seria trocado por uma implementação
com banco de dados (SQLite, PostgreSQL, etc.) sem precisar
alterar nada no serviço, pois ambos seguem o mesmo protocolo.
"""

from typing import Optional
from itertools import count

from .cliente import Cliente


class RepositorioClientes:
    """
    Repositório em memória para persistência de clientes.

    Usa um dicionário simples ``{id: Cliente}`` como storage interno.
    O id é gerado automaticamente por um contador incremental.

    Note:
        Os dados existem apenas enquanto a instância estiver em memória.
        Para persistência real, substitua esta classe por uma implementação
        que use banco de dados, mantendo a mesma interface pública.

    Example:
        >>> repo = RepositorioClientes()
        >>> c = repo.salvar(Cliente(nome="João", email="j@j.com", cpf="001"))
        >>> c.id
        1
        >>> repo.buscar_por_id(1).nome
        'João'
    """

    def __init__(self):
        self._dados: dict[int, Cliente] = {}
        self._contador = count(start=1)

    def salvar(self, cliente: Cliente) -> Cliente:
        """
        Persiste um novo cliente e atribui um id único.

        Args:
            cliente: Objeto ``Cliente`` sem id (id será gerado aqui).

        Returns:
            O mesmo objeto ``Cliente`` com o id preenchido.
        """
        cliente.id = next(self._contador)
        self._dados[cliente.id] = cliente
        return cliente

    def buscar_por_id(self, id: int) -> Optional[Cliente]:
        """
        Retorna o cliente com o id informado, ou ``None`` se não existir.

        Args:
            id: Identificador do cliente.

        Returns:
            O cliente encontrado ou ``None``.
        """
        return self._dados.get(id)

    def buscar_por_cpf(self, cpf: str) -> Optional[Cliente]:
        """
        Retorna o cliente com o CPF informado, ou ``None``.

        Args:
            cpf: CPF do cliente (apenas dígitos).

        Returns:
            O cliente encontrado ou ``None``.
        """
        return next((c for c in self._dados.values() if c.cpf == cpf), None)

    def listar(self) -> list[Cliente]:
        """
        Retorna todos os clientes cadastrados.

        Returns:
            Lista de clientes (pode ser vazia).
        """
        return list(self._dados.values())

    def atualizar(self, cliente: Cliente) -> Cliente:
        """
        Sobrescreve o cliente existente com os dados atualizados.

        Args:
            cliente: Cliente com id válido e dados novos.

        Returns:
            O cliente atualizado.
        """
        self._dados[cliente.id] = cliente
        return cliente

    def deletar(self, id: int) -> bool:
        """
        Remove o cliente pelo id.

        Args:
            id: Identificador do cliente a remover.

        Returns:
            ``True`` se removido, ``False`` se id não existia.
        """
        return self._dados.pop(id, None) is not None

    def cpf_existe(self, cpf: str) -> bool:
        """
        Verifica se um CPF já está registrado.

        Args:
            cpf: CPF a verificar.

        Returns:
            ``True`` se o CPF já consta no repositório.
        """
        return any(c.cpf == cpf for c in self._dados.values())
