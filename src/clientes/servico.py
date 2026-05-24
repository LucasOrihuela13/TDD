"""
Serviço de clientes — regras de negócio.

Toda a lógica que vai além de simples persistência fica aqui:
validações, verificação de unicidade de CPF e garantia de que
o cliente existe antes de atualizar ou deletar.
"""

from .cliente import Cliente
from .repositorio import RepositorioClientes
from .excecoes import ClienteNaoEncontrado, CpfJaCadastrado, DadosInvalidos


class ServicoClientes:
    """
    Coordena as operações de negócio sobre clientes.

    Recebe um ``RepositorioClientes`` por injeção de dependência,
    o que facilita os testes (passamos um repositório limpo a cada teste)
    e mantém as responsabilidades separadas.

    Args:
        repositorio: Instância do repositório de clientes.

    Example:
        >>> repo = RepositorioClientes()
        >>> svc = ServicoClientes(repo)
        >>> c = svc.cadastrar(Cliente(nome="Maria", email="m@m.com", cpf="999"))
        >>> c.id is not None
        True
    """

    def __init__(self, repositorio: RepositorioClientes):
        self._repo = repositorio

    # ------------------------------------------------------------------
    # Cadastrar
    # ------------------------------------------------------------------

    def cadastrar(self, cliente: Cliente) -> Cliente:
        """
        Valida e cadastra um novo cliente.

        Verifica se todos os campos obrigatórios estão preenchidos
        e se o CPF ainda não está em uso antes de persistir.

        Args:
            cliente: Dados do novo cliente (sem id).

        Returns:
            Cliente salvo com id gerado.

        Raises:
            DadosInvalidos: Se nome, e-mail ou CPF estiverem em branco.
            CpfJaCadastrado: Se o CPF já constar no repositório.

        Example:
            >>> svc.cadastrar(Cliente(nome="", email="a@a.com", cpf="1"))
            Traceback (most recent call last):
                ...
            clientes.excecoes.DadosInvalidos: nome é obrigatório
        """
        self._validar(cliente)

        if self._repo.cpf_existe(cliente.cpf):
            raise CpfJaCadastrado(f"CPF {cliente.cpf} já está cadastrado")

        return self._repo.salvar(cliente)

    # ------------------------------------------------------------------
    # Buscar
    # ------------------------------------------------------------------

    def buscar(self, id: int) -> Cliente:
        """
        Retorna o cliente com o id informado.

        Args:
            id: Identificador do cliente.

        Returns:
            O cliente encontrado.

        Raises:
            ClienteNaoEncontrado: Se o id não existir.
        """
        cliente = self._repo.buscar_por_id(id)
        if cliente is None:
            raise ClienteNaoEncontrado(f"nenhum cliente com id={id}")
        return cliente

    def listar(self) -> list[Cliente]:
        """
        Retorna todos os clientes cadastrados.

        Returns:
            Lista (possivelmente vazia) de clientes.
        """
        return self._repo.listar()

    # ------------------------------------------------------------------
    # Atualizar
    # ------------------------------------------------------------------

    def atualizar(self, cliente: Cliente) -> Cliente:
        """
        Atualiza os dados de um cliente existente.

        Confirma que o cliente existe e que os novos dados são válidos
        antes de persistir a alteração.

        Args:
            cliente: Cliente com id válido e campos atualizados.

        Returns:
            Cliente atualizado.

        Raises:
            ClienteNaoEncontrado: Se o id não existir.
            DadosInvalidos: Se campos obrigatórios estiverem em branco.
        """
        self.buscar(cliente.id)  # garante que existe
        self._validar(cliente)
        return self._repo.atualizar(cliente)

    # ------------------------------------------------------------------
    # Deletar
    # ------------------------------------------------------------------

    def deletar(self, id: int) -> None:
        """
        Remove o cliente com o id informado.

        Args:
            id: Identificador do cliente a ser removido.

        Raises:
            ClienteNaoEncontrado: Se o id não existir.
        """
        if not self._repo.deletar(id):
            raise ClienteNaoEncontrado(f"nenhum cliente com id={id}")

    # ------------------------------------------------------------------
    # Validação interna
    # ------------------------------------------------------------------

    def _validar(self, cliente: Cliente) -> None:
        """
        Verifica se os campos obrigatórios estão preenchidos.

        Args:
            cliente: Cliente a validar.

        Raises:
            DadosInvalidos: Se nome, e-mail ou CPF estiverem vazios.
        """
        if not cliente.nome:
            raise DadosInvalidos("nome é obrigatório")
        if not cliente.email:
            raise DadosInvalidos("e-mail é obrigatório")
        if not cliente.cpf:
            raise DadosInvalidos("CPF é obrigatório")
