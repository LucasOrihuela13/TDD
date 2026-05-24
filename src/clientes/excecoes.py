"""
Exceções customizadas da aplicação de clientes.

Centralizar as exceções em um módulo separado evita
imports circulares e deixa claro o contrato de erros
de cada camada.
"""


class ClienteNaoEncontrado(Exception):
    """
    Lançada quando uma operação de busca, atualização ou remoção
    não localiza o cliente informado.

    Example:
        >>> raise ClienteNaoEncontrado("id 42 não existe")
        Traceback (most recent call last):
            ...
        clientes.excecoes.ClienteNaoEncontrado: id 42 não existe
    """


class CpfJaCadastrado(ValueError):
    """
    Lançada quando se tenta cadastrar um CPF que já existe no sistema.

    Herda de ``ValueError`` porque representa uma entrada inválida
    para o estado atual dos dados.

    Example:
        >>> raise CpfJaCadastrado("CPF 111 já em uso")
        Traceback (most recent call last):
            ...
        clientes.excecoes.CpfJaCadastrado: CPF 111 já em uso
    """


class DadosInvalidos(ValueError):
    """
    Lançada quando campos obrigatórios estão ausentes ou em branco.

    Example:
        >>> raise DadosInvalidos("nome não pode ser vazio")
        Traceback (most recent call last):
            ...
        clientes.excecoes.DadosInvalidos: nome não pode ser vazio
    """
