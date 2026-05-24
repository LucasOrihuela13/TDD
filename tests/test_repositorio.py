"""Testes do repositório em memória."""

import pytest
from src.clientes.cliente import Cliente
from src.clientes.repositorio import RepositorioClientes


@pytest.fixture
def repo():
    """Repositório limpo para cada teste."""
    return RepositorioClientes()


@pytest.fixture
def cliente_base():
    return Cliente(nome="Fernanda", email="fer@email.com", cpf="77788899900")


class TestSalvar:

    def test_atribui_id_ao_salvar(self, repo, cliente_base):
        salvo = repo.salvar(cliente_base)
        assert salvo.id is not None

    def test_ids_sao_unicos_entre_clientes(self, repo):
        c1 = repo.salvar(Cliente(nome="A", email="a@a.com", cpf="001"))
        c2 = repo.salvar(Cliente(nome="B", email="b@b.com", cpf="002"))
        assert c1.id != c2.id

    def test_ids_incrementam_a_partir_de_1(self, repo):
        c1 = repo.salvar(Cliente(nome="A", email="a@a.com", cpf="001"))
        c2 = repo.salvar(Cliente(nome="B", email="b@b.com", cpf="002"))
        assert c1.id == 1
        assert c2.id == 2


class TestBuscar:

    def test_busca_por_id_existente(self, repo, cliente_base):
        salvo = repo.salvar(cliente_base)
        encontrado = repo.buscar_por_id(salvo.id)
        assert encontrado is not None
        assert encontrado.nome == "Fernanda"

    def test_busca_id_inexistente_retorna_none(self, repo):
        assert repo.buscar_por_id(999) is None

    def test_busca_por_cpf_existente(self, repo, cliente_base):
        repo.salvar(cliente_base)
        encontrado = repo.buscar_por_cpf("77788899900")
        assert encontrado is not None
        assert encontrado.nome == "Fernanda"

    def test_busca_cpf_inexistente_retorna_none(self, repo):
        assert repo.buscar_por_cpf("00000000000") is None


class TestListar:

    def test_lista_vazia_inicialmente(self, repo):
        assert repo.listar() == []

    def test_lista_todos_os_cadastrados(self, repo):
        repo.salvar(Cliente(nome="A", email="a@a.com", cpf="001"))
        repo.salvar(Cliente(nome="B", email="b@b.com", cpf="002"))
        repo.salvar(Cliente(nome="C", email="c@c.com", cpf="003"))
        assert len(repo.listar()) == 3


class TestAtualizar:

    def test_atualiza_nome_do_cliente(self, repo, cliente_base):
        salvo = repo.salvar(cliente_base)
        salvo.nome = "Fernanda Costa"
        repo.atualizar(salvo)
        assert repo.buscar_por_id(salvo.id).nome == "Fernanda Costa"


class TestDeletar:

    def test_deleta_cliente_existente(self, repo, cliente_base):
        salvo = repo.salvar(cliente_base)
        resultado = repo.deletar(salvo.id)
        assert resultado is True
        assert repo.buscar_por_id(salvo.id) is None

    def test_deletar_id_inexistente_retorna_false(self, repo):
        assert repo.deletar(999) is False


class TestCpfExiste:

    def test_retorna_true_para_cpf_cadastrado(self, repo, cliente_base):
        repo.salvar(cliente_base)
        assert repo.cpf_existe("77788899900") is True

    def test_retorna_false_para_cpf_nao_cadastrado(self, repo):
        assert repo.cpf_existe("00000000000") is False
