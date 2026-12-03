# ExoApi — Project Management REST API

![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-REST_API-009688?logo=fastapi&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-ORM-D71F00)
![SQL Server](https://img.shields.io/badge/SQL_Server-Database-CC2927)
![JWT](https://img.shields.io/badge/JWT-Authentication-000000)
![Pytest](https://img.shields.io/badge/Tests-40_passed-brightgreen?logo=pytest)
![Version](https://img.shields.io/badge/Version-1.0.0-blue)

## 1. Visão geral

A **ExoApi** é uma API REST para gerenciamento de projetos, desenvolvida como um projeto autoral em âmbito acadêmico, com foco na aplicação de conceitos de engenharia de software, desenvolvimento backend, persistência de dados, segurança e qualidade de software.

A aplicação disponibiliza operações de cadastro, consulta, atualização e exclusão de projetos, integradas a um sistema de autenticação baseado em JSON Web Tokens (JWT) e controle de acesso baseado em papéis (RBAC).

O desenvolvimento foi orientado pela separação de responsabilidades, organização modular, integridade dos dados, padronização das respostas HTTP, documentação de interfaces e validação automatizada das funcionalidades.

## 2. Funcionalidades

### Gerenciamento de projetos

- Cadastro de novos projetos.
- Listagem de projetos cadastrados.
- Consulta individual por identificador.
- Atualização de informações.
- Gerenciamento do estado de conclusão.
- Exclusão de projetos mediante autorização administrativa.

### Gerenciamento de usuários

- Cadastro de usuários.
- Validação de credenciais.
- Prevenção de cadastros duplicados.
- Armazenamento de senhas utilizando hash bcrypt.
- Autenticação baseada em JWT.
- Controle de acesso baseado em papéis.

### Infraestrutura e qualidade

- Persistência de dados em Microsoft SQL Server.
- Mapeamento objeto-relacional com SQLAlchemy.
- Validação e serialização de dados com Pydantic.
- Gerenciamento de configurações por variáveis de ambiente.
- Tratamento de exceções.
- Controle de transações e rollback.
- Documentação interativa com Swagger UI e ReDoc.
- Testes funcionais e de integração automatizados.
- Banco de dados exclusivo para testes.

## 3. Stack tecnológica

| Tecnologia | Aplicação |
|---|---|
| Python 3.13 | Linguagem de programação |
| FastAPI | Framework de desenvolvimento da API REST |
| SQLAlchemy | Object-Relational Mapping (ORM) |
| Microsoft SQL Server | Sistema gerenciador de banco de dados |
| PyODBC | Conectividade com o SQL Server |
| Pydantic | Validação e serialização de dados |
| PyJWT | Geração e validação de tokens |
| bcrypt | Algoritmo de hash de senhas |
| Passlib | Gerenciamento e verificação de hashes |
| Uvicorn | Servidor ASGI |
| Pytest | Automação de testes |
| FastAPI TestClient | Testes de integração HTTP |
| Swagger UI | Documentação interativa |
| OpenAPI | Especificação do contrato da API |
| Python-dotenv | Gerenciamento de variáveis de ambiente |
| Git | Controle de versão |
| GitHub | Hospedagem do código-fonte |

## 4. Arquitetura de software

A aplicação utiliza uma arquitetura em camadas, com componentes organizados de acordo com suas responsabilidades.

```mermaid
flowchart TD
    A[Cliente HTTP] --> B[FastAPI - Controllers]
    B --> C[Schemas - Pydantic]
    B --> D[Services]
    B --> E[Repositories]
    D --> E
    E --> F[Models - SQLAlchemy]
    F --> G[(SQL Server)]
    H[Core - Configuration] --> D
    H --> E
    H --> F
```

### Responsabilidades das camadas

| Camada | Responsabilidade |
|---|---|
| Controllers | Gerenciamento das requisições HTTP, endpoints e respostas |
| Services | Serviços de autenticação, autorização e segurança |
| Repositories | Abstração das operações de persistência |
| Models | Representação das entidades relacionais |
| Schemas | Validação, serialização e contratos de entrada e saída |
| Core | Configurações da aplicação e gerenciamento das conexões |
| Tests | Validação automatizada do comportamento da aplicação |

Essa organização favorece a manutenção, a evolução incremental, a testabilidade e a separação entre a interface HTTP e os mecanismos de persistência.

## 5. Estrutura do projeto

```text
ExoApi/
├── app/
│   ├── __init__.py
│   ├── main.py
│   │
│   ├── controllers/
│   │   ├── __init__.py
│   │   ├── projetos.py
│   │   └── usuarios.py
│   │
│   ├── core/
│   │   ├── __init__.py
│   │   └── config.py
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   └── models.py
│   │
│   ├── repositories/
│   │   ├── __init__.py
│   │   └── repositories.py
│   │
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── schemas.py
│   │
│   └── services/
│       ├── __init__.py
│       └── services.py
│
├── database/
│   ├── 001_create_tables.sql
│   └── 002_add_usuario_perfil.sql
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_database.py
│   ├── test_excecoes.py
│   ├── test_projetos.py
│   ├── test_seguranca.py
│   ├── test_sistema.py
│   └── test_usuarios.py
│
├── .env.example
├── .env.test.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 6. Modelagem do banco de dados

A aplicação utiliza duas entidades principais: Projetos e Usuarios.

```mermaid
erDiagram
    PROJETOS {
        int Id PK
        varchar Nome
        varchar Descricao
        bit Concluido
    }

    USUARIOS {
        int Id PK
        varchar Email UK
        varchar Senha
        varchar Perfil
    }
```

### Tabela Projetos

| Campo | Tipo | Restrições |
|---|---|---|
| Id | INT | Primary Key, Identity |
| Nome | VARCHAR(150) | NOT NULL |
| Descricao | VARCHAR(255) | NULL |
| Concluido | BIT | NOT NULL, DEFAULT 0 |

### Tabela Usuarios

| Campo | Tipo | Restrições |
|---|---|---|
| Id | INT | Primary Key, Identity |
| Email | VARCHAR(255) | NOT NULL, UNIQUE |
| Senha | VARCHAR(120) | NOT NULL |
| Perfil | VARCHAR(20) | NOT NULL, DEFAULT USER |

O campo Perfil possui uma restrição CHECK que permite exclusivamente os valores USER e ADMIN.

Na versão atual, os usuários e projetos são entidades independentes, sem relacionamento de propriedade individual entre os registros.

## 7. Pré-requisitos

Para executar a aplicação localmente, é necessário possuir:

- Python 3.13.
- Git.
- Microsoft SQL Server.
- Microsoft ODBC Driver 18 for SQL Server.
- SQL Server Management Studio (SSMS) ou ferramenta equivalente.
- Visual Studio Code ou outro editor de código.

O ambiente utilizado durante o desenvolvimento e a validação foi Windows, com SQL Server Express e autenticação integrada.

## 8. Instalação e configuração

### 8.1. Clonar o repositório

Clone o repositório utilizando o endereço disponibilizado na opção Code do GitHub.

Acesse o diretório do projeto:

```powershell
cd ExoApi
```

### 8.2. Criar o ambiente virtual

```powershell
python -m venv .venv
```

Ative o ambiente virtual:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 8.3. Instalar as dependências

```powershell
python -m pip install -r requirements.txt
```

Verifique a integridade das dependências:

```powershell
python -m pip check
```

### 8.4. Criar o banco de dados

No SQL Server, execute:

```sql
CREATE DATABASE Chapter;
```

Selecione o banco:

```sql
USE Chapter;
```

Execute os scripts disponíveis no diretório database, respeitando a ordem:

1. `001_create_tables.sql`
2. `002_add_usuario_perfil.sql`

Os scripts devem ser executados uma única vez em um banco inicialmente vazio.

### 8.5. Configurar as variáveis de ambiente

Crie o arquivo de configuração:

```powershell
Copy-Item .env.example .env
```

Configure as variáveis conforme o ambiente local:

```dotenv
ODBC_DRIVER=ODBC Driver 18 for SQL Server
SQL_SERVER=localhost\SQLEXPRESS
SQL_DATABASE=Chapter
SECRET_KEY=
```

A conexão utiliza autenticação integrada do Windows.

### 8.6. Gerar a chave JWT

Execute:

```powershell
python -c "import secrets; print(secrets.token_hex(32))"
```

Insira o valor gerado na variável SECRET_KEY do arquivo .env.

A chave deve ser mantida em ambiente privado e nunca disponibilizada no controle de versão.

## 9. Executando a aplicação

Na raiz do projeto, execute:

```powershell
python -m uvicorn app.main:app --reload
```

A aplicação estará disponível nos seguintes endereços:

| Recurso | URL |
|---|---|
| API REST | http://127.0.0.1:8000 |
| Swagger UI | http://127.0.0.1:8000/docs |
| ReDoc | http://127.0.0.1:8000/redoc |
| OpenAPI JSON | http://127.0.0.1:8000/openapi.json |
| Health Check | http://127.0.0.1:8000/health |

O endpoint de health check verifica a disponibilidade da aplicação, não a disponibilidade do banco de dados.

## 10. Endpoints da API

### Sistema

| Método | Endpoint | Descrição |
|---|---|---|
| GET | `/` | Informações da aplicação |
| GET | `/health` | Verificação de disponibilidade |

### Projetos

| Método | Endpoint | Descrição | Acesso |
|---|---|---|---|
| GET | `/projetos/` | Listar projetos | Público |
| GET | `/projetos/{projeto_id}` | Consultar projeto | Público |
| POST | `/projetos/` | Cadastrar projeto | Público |
| PUT | `/projetos/{projeto_id}` | Atualizar projeto | Público |
| DELETE | `/projetos/{projeto_id}` | Excluir projeto | ADMIN |

### Usuários

| Método | Endpoint | Descrição |
|---|---|---|
| POST | `/usuarios/register` | Cadastrar usuário |
| POST | `/usuarios/login` | Autenticar usuário e gerar JWT |

## 11. Exemplos de requisições

### 11.1. Cadastrar projeto

**POST /projetos/**

```json
{
    "Nome": "Sistema de Monitoramento Industrial",
    "Descricao": "Monitoramento de equipamentos utilizando IoT",
    "Concluido": false
}
```

Resposta: HTTP 201 Created.

```json
{
    "Nome": "Sistema de Monitoramento Industrial",
    "Descricao": "Monitoramento de equipamentos utilizando IoT",
    "Concluido": false,
    "Id": 1
}
```

### 11.2. Consultar projeto

**GET /projetos/1**

Resposta: HTTP 200 OK.

```json
{
    "Nome": "Sistema de Monitoramento Industrial",
    "Descricao": "Monitoramento de equipamentos utilizando IoT",
    "Concluido": false,
    "Id": 1
}
```

### 11.3. Atualizar projeto

**PUT /projetos/1**

```json
{
    "Nome": "Sistema de Monitoramento Industrial V2",
    "Descricao": "Sistema atualizado e validado",
    "Concluido": true
}
```

Resposta: HTTP 200 OK.

### 11.4. Cadastrar usuário

**POST /usuarios/register**

```json
{
    "Email": "usuario@example.com",
    "Senha": "Usuario@123"
}
```

Resposta: HTTP 201 Created.

```json
{
    "message": "Usuario usuario@example.com criado com sucesso."
}
```

As credenciais apresentadas são exclusivamente exemplos demonstrativos.

### 11.5. Autenticar usuário

**POST /usuarios/login**

Content-Type: application/x-www-form-urlencoded

```text
username=usuario@example.com
password=Usuario@123
```

Resposta: HTTP 200 OK.

```json
{
    "access_token": "<token_jwt>",
    "token_type": "bearer"
}
```

### 11.6. Excluir projeto

**DELETE /projetos/1**

```http
Authorization: Bearer <token_jwt>
```

A operação exige que o usuário autenticado possua o perfil ADMIN.

Resposta: HTTP 204 No Content.

Os identificadores apresentados nos exemplos são ilustrativos e dependem dos registros existentes no banco.

## 12. Autenticação e autorização

A aplicação implementa autenticação baseada em JSON Web Tokens, utilizando o algoritmo HS256.

### Características

| Propriedade | Configuração |
|---|---|
| Algoritmo | HS256 |
| Tipo de token | Bearer |
| Expiração | 30 minutos |
| Identificação do usuário | Claim sub |
| Controle de acesso | RBAC |
| Hash de senha | bcrypt |

### Controle de acesso baseado em papéis

| Operação | Não autenticado | USER | ADMIN |
|---|---|---|---|
| Listar projetos | Permitido | Permitido | Permitido |
| Consultar projeto | Permitido | Permitido | Permitido |
| Cadastrar projeto | Permitido | Permitido | Permitido |
| Atualizar projeto | Permitido | Permitido | Permitido |
| Excluir projeto | Negado | Negado | Permitido |

Todo usuário cadastrado pela API recebe automaticamente o perfil USER.

A atribuição de privilégios administrativos não é disponibilizada pelo endpoint público de cadastro.

### Configuração de um administrador

Cadastre inicialmente um usuário pela API e, utilizando uma conta autorizada no banco de dados, execute:

```sql
USE Chapter;

UPDATE dbo.Usuarios
SET Perfil = 'ADMIN'
WHERE Email = 'usuario@example.com';
```

### Fluxo de autorização

```mermaid
flowchart TD
    A[Requisicao DELETE] --> B{Token presente?}
    B -->|Nao| C[401 Unauthorized]
    B -->|Sim| D{Token valido e nao expirado?}
    D -->|Nao| C
    D -->|Sim| E{Usuario existente?}
    E -->|Nao| C
    E -->|Sim| F{Perfil ADMIN?}
    F -->|Nao| G[403 Forbidden]
    F -->|Sim| H{Projeto existente?}
    H -->|Nao| I[404 Not Found]
    H -->|Sim| J[Excluir projeto]
    J --> K[204 No Content]
```

O perfil do usuário é consultado no banco de dados durante a autorização, permitindo que alterações de privilégios sejam consideradas nas requisições subsequentes.

## 13. Tratamento de erros

A aplicação utiliza códigos HTTP padronizados para representar o resultado das operações.

| Código | Status | Aplicação |
|---|---|---|
| 200 | OK | Consulta, atualização ou autenticação bem-sucedida |
| 201 | Created | Criação de recursos |
| 204 | No Content | Exclusão bem-sucedida |
| 401 | Unauthorized | Autenticação ausente, inválida ou expirada |
| 403 | Forbidden | Ausência de autorização |
| 404 | Not Found | Recurso inexistente |
| 409 | Conflict | Conflito de dados, como e-mail duplicado |
| 422 | Unprocessable Entity | Falha na validação dos dados |
| 500 | Internal Server Error | Falha interna relacionada ao banco de dados |

### Exemplo de erro

```json
{
    "detail": "Projeto nao encontrado"
}
```

As exceções relacionadas ao SQLAlchemy são tratadas globalmente, evitando a exposição de detalhes internos do banco nas respostas HTTP.

As operações de escrita utilizam controle de transações e rollback em caso de falha no commit.

## 14. Documentação OpenAPI

A documentação da API é gerada automaticamente pelo FastAPI com base na especificação OpenAPI.

A interface Swagger UI disponibiliza:

- Descrição dos endpoints.
- Métodos HTTP.
- Parâmetros de requisição.
- Schemas de entrada e saída.
- Códigos de resposta.
- Autenticação por Bearer Token.
- Execução interativa das operações.

Acesse:

```text
http://127.0.0.1:8000/docs
```

A documentação alternativa está disponível em:

```text
http://127.0.0.1:8000/redoc
```

## 15. Estratégia de testes

O projeto possui uma suíte automatizada de testes funcionais e de integração, desenvolvida com Pytest e FastAPI TestClient.

Os testes verificam o comportamento da aplicação por meio de requisições HTTP e consultas diretas ao banco de dados.

### Distribuição dos testes

| Categoria | Quantidade | Resultado |
|---|---:|---|
| Sistema e documentação OpenAPI | 8 | Aprovados |
| Banco de dados | 5 | Aprovados |
| Gerenciamento de projetos | 9 | Aprovados |
| Cadastro e autenticação | 10 | Aprovados |
| Segurança e autorização | 7 | Aprovados |
| Tratamento de exceções | 1 | Aprovado |
| **Total** | **40** | **100% de aprovação** |

### Resultado da execução

```text
========================================
40 passed in 7.38s
========================================
```

Resultado registrado durante a validação da versão 1.0.0.

### Cenários avaliados

- Disponibilidade da aplicação.
- Conectividade com SQL Server.
- Estrutura do banco de dados.
- Persistência de registros.
- Operações CRUD.
- Validação de dados inválidos.
- Tratamento de recursos inexistentes.
- Prevenção de cadastros duplicados.
- Verificação do hash de senhas.
- Autenticação com credenciais válidas e inválidas.
- Validação de tokens JWT.
- Rejeição de tokens expirados.
- Prevenção de escalonamento de privilégios.
- Controle de acesso administrativo.
- Preservação de registros após tentativas de exclusão não autorizadas.
- Tratamento de falhas simuladas no banco.
- Conformidade dos contratos documentados no OpenAPI.

A taxa de aprovação representa os cenários implementados, não uma medição percentual da cobertura do código-fonte.

## 16. Configuração do ambiente de testes

Os testes utilizam um banco de dados separado, evitando interferência nos registros do ambiente de desenvolvimento.

### 16.1. Criar o banco

```sql
CREATE DATABASE Chapter_Test;
```

Selecione o banco:

```sql
USE Chapter_Test;
```

Execute os scripts da pasta database na ordem numérica.

### 16.2. Configurar as variáveis de ambiente

```powershell
Copy-Item .env.test.example .env.test
```

Configure:

```dotenv
ODBC_DRIVER=ODBC Driver 18 for SQL Server
SQL_SERVER=localhost\SQLEXPRESS
SQL_DATABASE=Chapter_Test
SECRET_KEY=
```

Gere uma chave JWT exclusiva para os testes.

O arquivo .env da aplicação também deve estar configurado, pois os módulos da aplicação são carregados durante a inicialização da suíte.

### 16.3. Executar todos os testes

```powershell
python -m pytest -v
```

### 16.4. Executar categorias específicas

```powershell
python -m pytest tests/test_projetos.py -v
```

```powershell
python -m pytest tests/test_usuarios.py -v
```

```powershell
python -m pytest tests/test_seguranca.py -v
```

### 16.5. Isolamento dos testes

A suíte utiliza fixtures para:

- Substituição das dependências de conexão com o banco.
- Configuração de uma chave JWT exclusiva.
- Preparação de registros temporários.
- Geração de usuários e tokens.
- Limpeza automática dos registros antes e depois dos testes.

**Atenção:** os registros das tabelas Projetos e Usuarios do banco Chapter_Test são removidos durante a execução da suíte. Esse banco deve ser utilizado exclusivamente para testes automatizados.

A estratégia atual foi projetada para execução sequencial dos testes.

## 17. Segurança e boas práticas

As seguintes práticas foram aplicadas durante o desenvolvimento:

- Separação de responsabilidades.
- Organização modular do código.
- Validação de dados na entrada da aplicação.
- Armazenamento de senhas com hash bcrypt.
- Autenticação por tokens com expiração.
- Controle de acesso baseado em papéis.
- Prevenção de atribuição pública de privilégios administrativos.
- Gerenciamento de segredos por variáveis de ambiente.
- Exclusão de arquivos sensíveis do controle de versão.
- Parametrização de consultas SQL.
- Gerenciamento de transações.
- Tratamento centralizado de exceções do banco.
- Isolamento do ambiente de testes.
- Testes automatizados de regressão.
- Versionamento das dependências.

## 18. Possibilidades de evolução

A arquitetura atual permite a evolução incremental do sistema. Entre as possíveis extensões estão:

- Paginação, ordenação e filtragem de projetos.
- Associação de projetos a usuários.
- Ampliação das regras de autorização.
- Gerenciamento de equipes e permissões granulares.
- Refresh tokens e mecanismos de revogação.
- Auditoria de operações e logs estruturados.
- Migrações automatizadas com Alembic.
- Containerização com Docker.
- Integração contínua com GitHub Actions.
- Análise de cobertura com pytest-cov.
- Testes de carga e desempenho.
- Monitoramento e observabilidade.
- Integração com aplicações frontend.
- Implantação em infraestrutura cloud.

Esses recursos representam possibilidades de evolução e não fazem parte das funcionalidades implementadas na versão atual.

## 19. Limitações do ambiente atual

A versão 1.0.0 foi desenvolvida e validada em ambiente local.

As configurações de CORS, confiança no certificado do SQL Server, gerenciamento de segredos, HTTPS e controle de acesso às operações públicas devem ser revisadas antes de uma eventual implantação em produção.

Os resultados dos testes demonstram o comportamento esperado nos cenários avaliados, mas não substituem uma auditoria completa de segurança, desempenho ou disponibilidade.

## 20. Autor

**João Pedro Silva Valentim**

Projeto autoral desenvolvido em âmbito acadêmico, com foco em engenharia de software, desenvolvimento backend, arquitetura de APIs, bancos de dados relacionais, segurança e automação de testes.

---

**ExoApi — Project Management REST API**

Versão 1.0.0