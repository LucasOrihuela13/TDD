# clientes-crud-py

![Python](https://img.shields.io/badge/Python-3.11%2B-blue)
![pytest](https://img.shields.io/badge/testes-36%20passando-brightgreen)
![TDD](https://img.shields.io/badge/metodologia-TDD-orange)

CRUD de cadastro de clientes desenvolvido com **Test-Driven Development (TDD)** em Python.

Atividade acadêmica individual — disciplina de Engenharia/Qualidade de Software.

---

## Sobre o projeto

Sistema de gerenciamento de clientes com as operações criar, buscar, atualizar e deletar, construído seguindo o ciclo **Red → Green → Refactor** do TDD: os testes são escritos antes do código de produção.

O projeto não usa banco de dados — o armazenamento é em memória — para manter o foco no processo de desenvolvimento orientado a testes, sem dependências de infraestrutura.

---

## Tecnologias

| Ferramenta | Versão  | Para quê                                        |
|------------|---------|-------------------------------------------------|
| Python     | 3.11+   | Linguagem principal                             |
| pytest     | 9.0+    | Framework de testes unitários                   |
| pdoc       | 16.0+   | Geração automática de documentação HTML         |

---

## Estrutura do projeto

```
clientes-crud-py/
├── src/
│   └── clientes/
│       ├── __init__.py       # exporta a API pública do pacote
│       ├── cliente.py        # entidade Cliente (dataclass)
│       ├── excecoes.py       # exceções customizadas
│       ├── repositorio.py    # persistência em memória
│       └── servico.py        # regras de negócio
├── tests/
│   ├── test_cliente.py       # testes do modelo (6)
│   ├── test_repositorio.py   # testes da camada de dados (14)
│   └── test_servico.py       # testes das regras de negócio (16)
├── docs/                     # documentação gerada pelo pdoc
├── requirements.txt
└── README.md
```

---

## Como rodar

**Pré-requisitos:** Python 3.11+ instalado.

```bash
# 1. clonar o repositório
git clone https://github.com/seu-usuario/clientes-crud-py.git
cd clientes-crud-py

# 2. instalar as dependências
pip install -r requirements.txt
```

### Executar os testes

```bash
pytest tests/ -v
```

Saída esperada:

```
36 passed in 0.09s
```

### Rodar um arquivo ou classe específica

```bash
# só os testes de serviço
pytest tests/test_servico.py -v

# só testes de uma classe
pytest tests/test_servico.py::TestCadastrar -v
```

---

## Documentação do código

A documentação é gerada automaticamente pelo **pdoc** a partir das docstrings presentes no código-fonte.

### Gerar

```bash
python -m pdoc src/clientes -o docs/
```

### Visualizar

```bash
# serve localmente com atualização automática ao editar o código
python -m pdoc src/clientes

# ou abra o arquivo gerado diretamente no navegador
open docs/index.html        # macOS
xdg-open docs/index.html    # Linux
start docs/index.html       # Windows
```

---

## TDD aplicado neste projeto

O desenvolvimento seguiu o ciclo:

```
🔴 Red      → escrever o teste antes do código (ele falha)
🟢 Green    → implementar o mínimo para o teste passar
🔵 Refactor → melhorar o código sem quebrar os testes
```

Exemplo real — o teste de CPF duplicado foi escrito **antes** de qualquer validação existir:

```python
# 1. RED — teste escrito, implementação ainda não existe
def test_cpf_duplicado_lanca_cpf_ja_cadastrado(self, svc):
    svc.cadastrar(novo(cpf="11111111111"))
    with pytest.raises(CpfJaCadastrado):
        svc.cadastrar(novo(nome="Outro", email="o@o.com", cpf="11111111111"))

# 2. GREEN — mínimo implementado no ServicoClientes
if self._repo.cpf_existe(cliente.cpf):
    raise CpfJaCadastrado(f"CPF {cliente.cpf} já está cadastrado")

# 3. REFACTOR — _validar() extraído para centralizar validações repetidas
```

---

## Cobertura dos testes

| Arquivo de testes       | Cenários cobertos                               | Testes |
|-------------------------|-------------------------------------------------|--------|
| `test_cliente.py`       | Criação, igualdade, remoção de espaços, repr    | 6      |
| `test_repositorio.py`   | Salvar, buscar, listar, atualizar, deletar      | 14     |
| `test_servico.py`       | Cadastro, validações, CPF duplicado, update, delete | 16 |
| **Total**               |                                                 | **36** |

---

## Licença

Distribuído sob a licença MIT. Consulte o arquivo `LICENSE` para mais informações.
