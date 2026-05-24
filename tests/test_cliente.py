"""Testes da entidade Cliente."""

import pytest
from src.clientes.cliente import Cliente


class TestClienteCriacao:
    """Testes básicos de criação e atributos."""

    def test_cria_cliente_com_campos_basicos(self):
        c = Cliente(nome="João Silva", email="joao@email.com", cpf="12345678901")
        assert c.nome == "João Silva"
        assert c.email == "joao@email.com"
        assert c.cpf == "12345678901"

    def test_id_comeca_nulo(self):
        c = Cliente(nome="A", email="a@a.com", cpf="001")
        assert c.id is None

    def test_remove_espacos_dos_campos(self):
        # usuário digitou espaço acidental no começo/fim
        c = Cliente(nome="  Maria  ", email=" m@m.com ", cpf=" 111 ")
        assert c.nome == "Maria"
        assert c.email == "m@m.com"
        assert c.cpf == "111"

    def test_repr_contem_nome_e_id(self):
        c = Cliente(nome="Carlos", email="c@c.com", cpf="555")
        c.id = 7
        assert "Carlos" in repr(c)
        assert "7" in repr(c)


class TestClienteIgualdade:
    """Dataclass usa igualdade por valor por padrão."""

    def test_clientes_iguais_quando_mesmos_valores(self):
        c1 = Cliente(nome="X", email="x@x.com", cpf="000", id=1)
        c2 = Cliente(nome="X", email="x@x.com", cpf="000", id=1)
        assert c1 == c2

    def test_clientes_diferentes_quando_ids_diferem(self):
        c1 = Cliente(nome="X", email="x@x.com", cpf="000", id=1)
        c2 = Cliente(nome="X", email="x@x.com", cpf="000", id=2)
        assert c1 != c2
