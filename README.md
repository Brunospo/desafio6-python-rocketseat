# 💼 API Financeira - Pessoa Física e Jurídica

Esta é uma API REST desenvolvida em Python com Flask, voltada para operações financeiras de pessoas físicas e jurídicas. A aplicação permite criar perfis, listar registros, consultar extratos e realizar saques, com persistência em SQLite e deploy via Docker Compose.

---

## 🚀 Funcionalidades

### Pessoa Física

- `POST /pessoa_fisica`  
  Cria um novo registro de pessoa física.

- `GET /pessoas_fisicas`  
  Lista todas as pessoas físicas cadastradas.

- `GET /pessoa_fisica/<nome_completo>`  
  Consulta o extrato financeiro de uma pessoa física pelo nome.

- `POST /pessoa_fisica/sacar`  
  Realiza saque para uma pessoa física.

### Pessoa Jurídica

- `POST /pessoa_juridica`  
  Cria um novo registro de pessoa jurídica.

- `GET /pessoas_juridicas`  
  Lista todas as pessoas jurídicas cadastradas.

- `GET /pessoa_juridica/<nome_fantasia>`  
  Consulta o extrato financeiro de uma empresa pelo nome fantasia.

- `POST /pessoa_juridica/sacar`  
  Realiza saque para uma pessoa jurídica.

## 📥 Campos obrigatórios por rota

### Pessoa Física

`POST/pessoa_fisica`

Para cadastrar uma nova pessoa física, os seguintes campos são obrigatórios no corpo da requisição:

- `nome_completo` (string)
- `renda_mensal` (float)
- `idade` (int)
- `celular` (string)
- `email` (string)
- `categoria` (string)
- `saldo` (float)

Para realizar um saque, os seguintes campos são obrigatórios:

- `nome_completo` (string)
- `quantia` (float)

### Pessoa Juridica

`POST/pessoa_fisica`

Para cadastrar uma nova pessoa física, os seguintes campos são obrigatórios no corpo da requisição:

- `nome_fantasia` (string)
- `faturamento` (float)
- `idade` (int)
- `celular` (string)
- `email_corporativo` (string)
- `categoria` (string)
- `saldo` (float)

Para realizar um saque, os seguintes campos são obrigatórios:

- `nome_fantasia` (string)
- `quantia` (float)

## 🐳 Como rodar com Docker Compose

```bash
# Build e inicialização em segundo plano
docker compose up --build -d
```

### A aplicação estará disponível em <http://localhost:3000>

## 🧪 Testes

Os testes são escritos com pytest. Para rodar localmente:

```bash
pip install -r requirements.txt
```

Vá até a pasta de teste:

```bash
cd tests
```

execute o comando:

```bash
pytest -s -v
```

## 🛠 Tecnologias

- Python 3.11
- Flask
- SQLite
- SQLAlchemy
- Pydantic
- Docker & Docker Compose
- Pytest

## 📂 Banco de Dados

O banco ``storage.db`` é criado automaticamente na primeira execução do container, utilizando o script ``init/schema.sql``. Ele contém as tabelas:

- pessoa_fisica
- pessoa_juridica

Com dados de exemplo para testes e validação.

## 📌 Observações

- O campo saldo é atualizado diretamente no banco após operações de saque.
- Validações de entrada são feitas com Pydantic, e erros são tratados com respostas HTTP padronizadas.
- O projeto segue uma arquitetura limpa com separação clara entre camadas.
