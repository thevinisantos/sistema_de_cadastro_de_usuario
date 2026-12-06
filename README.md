# 👤 Sistema de Cadastro de Usuários (CRUD - CLI)

Aplicação de linha de comando desenvolvida em **Python** para cadastrar, consultar, editar e remover usuários, com persistência de dados em **JSON**.

O projeto tem finalidade educacional e de portfólio: praticar lógica de programação, manipulação de dados estruturados e organização de código.

---

## 📸 Preview do Projeto

<p align="center">
  <img src="assets/preview.png" alt="Menu principal do sistema" width="600">
</p>

---

## 🚀 Funcionalidades

| Operação | Funcionalidade |
|---|---|
| Create | Cadastro de usuários com nome, idade e e-mail |
| Read | Listagem de todos os usuários |
| Read | Busca por nome completo ou parcial, sem diferenciar maiúsculas de minúsculas |
| Update | Edição do nome, da idade, do e-mail ou de todos os campos |
| Delete | Remoção de usuários pelo número exibido na lista |

### Validações

- O nome não pode ser vazio.
- A idade deve ser um número inteiro maior que zero.
- O e-mail deve conter `@` e `.` (validação básica).
- Opções de menu e números de usuário inválidos são recusados com uma mensagem de erro.

---

## 🛠️ Tecnologias e Conceitos

- **Python**, usando apenas a biblioteca padrão (`json` e `os`)
- **JSON** para persistência dos dados
- Listas, dicionários e funções
- Estruturas `match/case`
- Tratamento de exceções com `try/except`
- **Git** e **GitHub** para versionamento

---

## 📂 Estrutura do Projeto

```text
sistema_de_cadastro_de_usuario/
├── assets/
│   └── preview.png
├── .gitignore
├── LICENSE
├── README.md
├── requirements.txt
└── sistema-cadastro-usuarios.py
```

---

## 💻 Como Executar

### Requisitos

- **Python 3.10 ou superior** (necessário para o `match/case`)
- **Git**, para clonar o repositório

### 1. Clonar o repositório

```bash
git clone https://github.com/thevinisantos/sistema_de_cadastro_de_usuario.git
cd sistema_de_cadastro_de_usuario
```

### 2. Criar e ativar o ambiente virtual (opcional)

O projeto não possui dependências externas, mas o ambiente virtual mantém o desenvolvimento isolado.

**Linux/macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Executar a aplicação

**Linux/macOS:**

```bash
python3 sistema-cadastro-usuarios.py
```

**Windows:**

```powershell
python sistema-cadastro-usuarios.py
```

---

## 🧭 Exemplo de Uso

Menu principal:

```text
--- Sistema de Cadastro de Usuários ---

1 - Cadastrar usuário:
2 - Listar usuário:
3 - Buscar usuário por nome:
4 - Editar usuário:
5 - Remover usuário:
0 - Sair

Escolha a opção desejada:
```

Cadastro (opção `1`):

```text
--- Cadastro de Usuário: ---

Digite o seu nome: Ana Souza
Digite a sua idade: 21
Digite o seu e-mail: ana@email.com

Usuário cadastrado com êxito!
```

---

## 💾 Persistência dos Dados

Os registros são salvos em `dados/usuarios.json`. A pasta e o arquivo são criados automaticamente no primeiro salvamento, e o arquivo de dados não é versionado no Git.

```json
[
  {
    "nome": "Ana Souza",
    "idade": 21,
    "e-mail": "ana@email.com"
  }
]
```

> **Atenção:** se o arquivo JSON estiver corrompido, o sistema inicia com a lista vazia, e o próximo salvamento sobrescreve o conteúdo anterior.

---

## 🔄 Melhorias Futuras

- Tratar o arquivo JSON corrompido sem risco de perda de dados
- Refatorar o código e centralizar validações repetidas
- Adicionar testes
- Avaliar o uso de Programação Orientada a Objetos
- Criar uma API REST com FastAPI
- Substituir o JSON por um banco de dados relacional
- Containerizar a aplicação com Docker

---

## 📄 Licença

Este projeto está sob a licença MIT.
Consulte o arquivo [LICENSE](LICENSE) para mais informações.
