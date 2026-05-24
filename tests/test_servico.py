"""
Testes do ServicoClientes — regras de negócio.

Estes são os testes mais importantes do projeto: validam as
decisões da camada de serviço de forma isolada do repositório.
Cada teste usa um repositório e um serviço zerados via fixture.
"""

import pytest
from src.clientes.cliente import Cliente
from src.clientes.repositorio import RepositorioClientes
from src.clientes.servico import ServicoClientes
from src.clientes.excecoes import ClienteNaoEncontrado, CpfJaCadastrado, DadosInvalidos


@pytest.fixture
def svc():
    """Serviço com repositório limpo para cada teste."""
    return ServicoClientes(RepositorioClientes())


def novo(nome="Teste", email="t@t.com", cpf="12300000000"):
    """Atalho para criar um Cliente de teste."""
    return Cliente(nome=nome, email=email, cpf=cpf)


# ──────────────────────────────────────────────────────────────
# Cadastrar
# ──────────────────────────────────────────────────────────────

class TestCadastrar:

    def test_cadastra_cliente_valido(self, svc):
        c = svc.cadastrar(novo())
        assert c.id is not None

    def test_nome_em_branco_lanca_dados_invalidos(self, svc):
        with pytest.raises(DadosInvalidos, match="nome"):
            svc.cadastrar(novo(nome=""))

    def test_email_em_branco_lanca_dados_invalidos(self, svc):
        with pytest.raises(DadosInvalidos, match="e-mail"):
            svc.cadastrar(novo(email=""))

    def test_cpf_em_branco_lanca_dados_invalidos(self, svc):
        with pytest.raises(DadosInvalidos, match="CPF"):
            svc.cadastrar(novo(cpf=""))

    def test_cpf_duplicado_lanca_cpf_ja_cadastrado(self, svc):
        svc.cadastrar(novo(cpf="11111111111"))
        with pytest.raises(CpfJaCadastrado):
            svc.cadastrar(novo(nome="Outro", email="o@o.com", cpf="11111111111"))

    def test_dois_clientes_com_cpfs_diferentes_ok(self, svc):
        c1 = svc.cadastrar(novo(cpf="11111111111"))
        c2 = svc.cadastrar(novo(cpf="22222222222"))
        assert c1.id != c2.id


# ──────────────────────────────────────────────────────────────
# Buscar
# ──────────────────────────────────────────────────────────────

class TestBuscar:

    def test_busca_cliente_cadastrado(self, svc):
        salvo = svc.cadastrar(novo(nome="Pedro"))
        encontrado = svc.buscar(salvo.id)
        assert encontrado.nome == "Pedro"

    def test_busca_id_inexistente_lanca_excecao(self, svc):
        with pytest.raises(ClienteNaoEncontrado):
            svc.buscar(999)

    def test_listar_retorna_vazio_sem_cadastros(self, svc):
        assert svc.listar() == []

    def test_listar_retorna_todos(self, svc):
        svc.cadastrar(novo(cpf="001"))
        svc.cadastrar(novo(cpf="002"))
        svc.cadastrar(novo(cpf="003"))
        assert len(svc.listar()) == 3


# ──────────────────────────────────────────────────────────────
# Atualizar
# ──────────────────────────────────────────────────────────────

class TestAtualizar:

    def test_atualiza_dados_do_cliente(self, svc):
        salvo = svc.cadastrar(novo(nome="Nome Velho"))
        salvo.nome = "Nome Novo"
        atualizado = svc.atualizar(salvo)
        assert atualizado.nome == "Nome Novo"

    def test_atualizar_cliente_inexistente_lanca_excecao(self, svc):
        fantasma = novo()
        fantasma.id = 999
        with pytest.raises(ClienteNaoEncontrado):
            svc.atualizar(fantasma)

    def test_atualizar_com_nome_vazio_lanca_dados_invalidos(self, svc):
        salvo = svc.cadastrar(novo())
        salvo.nome = ""
        with pytest.raises(DadosInvalidos):
            svc.atualizar(salvo)


# ──────────────────────────────────────────────────────────────
# Deletar
# ──────────────────────────────────────────────────────────────

class TestDeletar:

    def test_deleta_cliente_existente(self, svc):
        salvo = svc.cadastrar(novo())
        svc.deletar(salvo.id)
        with pytest.raises(ClienteNaoEncontrado):
            svc.buscar(salvo.id)

    def test_deletar_id_inexistente_lanca_excecao(self, svc):
        with pytest.raises(ClienteNaoEncontrado):
            svc.deletar(999)

    def test_lista_diminui_apos_delecao(self, svc):
        salvo = svc.cadastrar(novo())
        svc.deletar(salvo.id)
        assert svc.listar() == []
