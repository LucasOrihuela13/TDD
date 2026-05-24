"""
Módulo que define a entidade Cliente.

Este é o modelo central da aplicação, representando
um cliente cadastrado no sistema.
"""

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class Cliente:
    """
    Representa um cliente do sistema.

    Attributes:
        nome: Nome completo do cliente.
        email: Endereço de e-mail. Deve ser único no sistema.
        cpf: CPF com apenas dígitos, sem pontuação (ex: ``"12345678901"``).
        id: Identificador interno gerado automaticamente. Não precisa
            ser informado na criação.

    Example:
        >>> c = Cliente(nome="Ana Lima", email="ana@mail.com", cpf="11122233344")
        >>> c.nome
        'Ana Lima'
        >>> c.id is None
        True
    """

    nome: str
    email: str
    cpf: str
    id: Optional[int] = field(default=None)

    def __post_init__(self):
        """Remove espaços em branco acidentais dos campos de texto."""
        self.nome = self.nome.strip()
        self.email = self.email.strip()
        self.cpf = self.cpf.strip()

    def __repr__(self) -> str:
        return f"Cliente(id={self.id}, nome='{self.nome}', cpf='{self.cpf}')"
