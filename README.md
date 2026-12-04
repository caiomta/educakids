# EducaKids

Aplicação web educacional infantil construída com **Flask**, **SQLAlchemy**, **Marshmallow** e **JavaScript (ES Modules)**, oferecendo autenticação segura baseada em sessões e JWT em cookies `HttpOnly`, gerenciamento completo de conta e quatro jogos interativos voltados ao público infantil.

---

## Sumário

- [Funcionalidades](#funcionalidades)
- [Tecnologias Utilizadas](#tecnologias-utilizadas)
- [Arquitetura e Estrutura do Projeto](#arquitetura-e-estrutura-do-projeto)
- [Modelo de Dados](#modelo-de-dados)
- [Autenticação e Gerenciamento de Sessão](#autenticação-e-gerenciamento-de-sessão)
- [Pré-requisitos e Instalação](#pré-requisitos-e-instalação)
- [Variáveis de Ambiente](#variáveis-de-ambiente)
- [Como Executar](#como-executar)
- [Documentação da API (Swagger / OpenAPI)](#documentação-da-api-swagger--openapi)
  - [Endpoints da API](#endpoints-da-api)
  - [Formato Padrão das Respostas](#formato-padrão-das-respostas)
  - [Regras de Validação](#regras-de-validação)
  - [Exemplos de Uso com `curl`](#exemplos-de-uso-com-curl)
- [Rotas Web (Interface / Views)](#rotas-web-interface--views)
- [Migrações de Banco de Dados](#migrações-de-banco-de-dados)

---

## Funcionalidades

- **Autenticação de Usuários**: cadastro de conta, login, logout e verificação de status da sessão com senhas protegidas via `bcrypt`.
- **Gerenciamento de Conta (`/minha-conta`)**: consulta dos dados do usuário autenticado, edição de nome, edição de e-mail, alteração de senha e exclusão da conta mediante confirmação de senha.
- **Catálogo e Busca de Jogos (`/inicio`)**: página inicial autenticada com barra de pesquisa em tempo real para filtrar os jogos disponíveis.
- **Jogos Educativos Interativos**:
  - **Quem sou eu?** (`/jogos/quem-sou-eu`): associação entre sombras e imagens.
  - **Memória das Emoções** (`/jogos/jogo-da-memoria`): jogo da memória focado no reconhecimento de emoções.
  - **Jogo das Cores** (`/jogos/jogo-das-cores`): atividade de arrastar e soltar (*drag and drop*) para associar círculos coloridos aos seus respectivos alvos.
  - **Vamos Contar** (`/jogos/vamos-contar`): atividade interativa de contagem e coordenação.
- **Documentação Interativa da API**: especificação OpenAPI 3.0.3 e interface **Swagger UI** integradas diretamente sob `/api/docs`.

---

## Tecnologias Utilizadas

### Backend
- **Python 3** & **Flask 3.1.1**: servidor web, blueprints (`api` e `views`), templates Jinja2 e middlewares.
- **SQLAlchemy 2.0.41** & **Flask-SQLAlchemy 3.1.1**: ORM e mapeamento declarativo dos modelos `User` e `Session`.
- **Flask-Migrate 4.1.0** & **Alembic 1.16.1**: versionamento e migrações de banco de dados (SQLite por padrão).
- **Marshmallow 4.0.0** & **flask-marshmallow 1.3.0**: validação e desserialização de payloads JSON.
- **Flask-Bcrypt 1.0.1** & **bcrypt 4.3.0**: hashing seguro de senhas.
- **PyJWT 2.10.1**: geração e verificação de tokens JWT (`HS256`).
- **python-dotenv 1.1.0**: carregamento de variáveis de ambiente a partir de `.env`.

### Frontend
- **Jinja2 3.1.6**, **HTML5**, **CSS3** e **JavaScript (ES Modules)**.
- **Web Component `<app-header>`** (`app/static/js/app-header.js`): cabeçalho reutilizável com Shadow DOM configurado via atributos (`data-home`, `data-back`, `data-login`, `data-register`, `data-my-account`).

### Documentação da API
- **OpenAPI 3.0.3** (`app/controllers/api/openapi.json`).
- **Swagger UI** (`swagger-ui-dist@5.21.0` via CDN em `app/templates/swagger-ui.html`).

---

## Arquitetura e Estrutura do Projeto

A aplicação segue uma arquitetura em camadas organizada por **Blueprints** (`api` em `/api` e `views` em `/`), **Controllers**, **Services**, **Models**, **Schemas** e **DTOs**:

```text
programando-o-futuro-final/
├── app/
│   ├── __init__.py                   # Application Factory (create_app), inicialização de extensões e blueprints
│   ├── exceptions.py                 # Exceções de domínio e HTTP customizadas (401, 409, etc.)
│   ├── extensions.py                 # Instâncias de SQLAlchemy (db), Marshmallow (ma), Migrate e Bcrypt
│   ├── controllers/
│   │   ├── __init__.py               # Importação dos blueprints, middlewares e error handlers
│   │   ├── blueprints.py             # Definição dos blueprints `api` (/api) e `views` (/)
│   │   ├── dtos.py                   # ResponseDto, SuccessResponseDto e ErrorResponseDto
│   │   ├── error_handlers.py         # Tratadores globais de erro para a API (400, 401, HttpException, 500)
│   │   ├── middlewares.py            # Validação de sessão (before_request) e gestão de cookies (after_request)
│   │   ├── api/
│   │   │   ├── __init__.py           # Registro dos controllers da API
│   │   │   ├── auth_controller.py    # Endpoints /api/auth/*
│   │   │   ├── user_controller.py    # Endpoints /api/my-account*
│   │   │   ├── docs_controller.py    # Endpoints /api/openapi.json e /api/docs (Swagger UI)
│   │   │   ├── openapi.json          # Especificação OpenAPI 3.0.3 da API
│   │   │   └── schemas/
│   │   │       ├── auth_schemas.py   # Schemas Marshmallow de cadastro e login
│   │   │       └── user_schemas.py   # Schemas Marshmallow de atualização e exclusão de conta
│   │   └── views/
│   │       ├── __init__.py           # Registro dos controllers de páginas HTML
│   │       ├── index_controller.py   # Rota /
│   │       ├── auth_controller.py    # Rotas /entrar e /cadastro
│   │       ├── home_controller.py    # Rota /inicio
│   │       ├── user_controller.py    # Rota /minha-conta
│   │       └── game_controller.py    # Rotas /jogos/*
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py                   # Modelo User (tabela users)
│   │   └── session.py                # Modelo Session (tabela sessions)
│   ├── services/
│   │   ├── auth_service.py           # Regras de negócio de cadastro, login, logout e status
│   │   ├── session_service.py        # Criação/renovação/rotação de sessões, JWT e cookies
│   │   └── user_service.py           # Operações CRUD e validações de usuário com bloqueio transacional
│   ├── static/
│   │   ├── css/                      # Folhas de estilo das páginas e jogos
│   │   ├── images/                   # Imagens, ícones e sprites dos jogos
│   │   └── js/                       # Scripts ES Modules (auth, my-account, app-header, request-utils e jogos)
│   └── templates/                    # Templates HTML Jinja2 (páginas, jogos e swagger-ui.html)
├── migrations/                       # Ambiente Alembic e scripts de migração
│   └── versions/62754d193c0f_init.py # Migração inicial criando users e sessions
├── config.py                         # Classe Config carregando variáveis de ambiente (.env)
├── requirements.txt                  # Dependências Python pinadas
├── run.py                            # Ponto de entrada alternativo para execução em debug
└── README.md
```

---

## Modelo de Dados

O banco de dados possui duas tabelas principais relacionadas (`1:N` entre `users` e `sessions`, com `cascade="all, delete-orphan"`):

### Tabela `users` (`app/models/user.py`)

| Coluna | Tipo | Restrições | Descrição |
| --- | --- | --- | --- |
| `id` | `UUID` | `PRIMARY KEY`, `UNIQUE`, `NOT NULL` | Identificador único gerado automaticamente (`uuid4`). |
| `name` | `String` | `NOT NULL` | Nome do usuário. |
| `email` | `String` | `UNIQUE`, `NOT NULL` | E-mail único de acesso. |
| `password_hash` | `String` | `NOT NULL` | Hash `bcrypt` da senha. |

### Tabela `sessions` (`app/models/session.py`)

| Coluna | Tipo | Restrições | Descrição |
| --- | --- | --- | --- |
| `id` | `UUID` | `PRIMARY KEY`, `UNIQUE`, `NOT NULL` | Identificador único da sessão (`uuid4`). |
| `user_id` | `UUID` | `FOREIGN KEY (users.id)`, `NOT NULL` | Referência ao usuário dono da sessão. |
| `created_at` | `DateTime(timezone=True)` | `NOT NULL` | Data/hora de criação em UTC. |
| `updated_at` | `DateTime(timezone=True)` | `NOT NULL` | Data/hora da última atualização/rotação em UTC. |
| `expires_at` | `DateTime(timezone=True)` | `NOT NULL` | Data/hora de expiração calculada via `SESSION_EXPIRATION_SECS`. |
| `refresh_token` | `String` | `UNIQUE`, `INDEX`, `NOT NULL` | Token opaco gerado via `secrets.token_urlsafe(32)`. |

---

## Autenticação e Gerenciamento de Sessão

A autenticação é gerenciada por `app/services/session_service.py` e pelos middlewares em `app/controllers/middlewares.py`:

1. **Login (`POST /api/auth/login`)**:
   - Valida e-mail e senha com `bcrypt`.
   - Cria um registro na tabela `sessions` com um `refresh_token` único.
   - Gera um JWT `access_token` assinado com `HS256` contendo `session_id`, `user_id`, `name` e `email`.
   - Grava ambos em cookies `HttpOnly` (`access_token` e `refresh_token`) com `path="/"`:
     - Em `production`: `secure=True`, `samesite="Strict"`.
     - Em `development` (padrão): `secure=False`, `samesite="Lax"`.
2. **Validação e Renovação Automática**:
   - Em cada requisição protegida (`api_before_request` ou `views_before_request`), o sistema valida primeiro o cookie `access_token`.
   - Se o `access_token` estiver ausente, inválido ou expirado, mas existir um `refresh_token` válido e não expirado na tabela `sessions`, a sessão é renovada automaticamente: gera-se um novo `refresh_token` (rotação), estende-se `expires_at` e emite-se um novo `access_token` via `Set-Cookie`.
   - Caso nenhum dos tokens seja válido, a API retorna `401 Não autorizado.` limpando os cookies, e as rotas de interface redirecionam para `/entrar`.
3. **Atualização de Dados da Conta**:
   - Ao atualizar nome, e-mail ou senha (`PUT /api/my-account/name`, `/email`, `/password`), o middleware `api_after_request` remove o cookie `access_token`. Na requisição seguinte, o `refresh_token` regenera automaticamente o JWT com os dados atualizados do usuário.

---

## Pré-requisitos e Instalação

- **Python 3.10+** (recomendado Python 3.12 ou superior)
- **pip** e **venv**

### 1. Clonar o repositório e criar o ambiente virtual

```bash
git clone <url-do-repositorio>
cd programando-o-futuro-final
python -m venv .venv
```

Ative o ambiente virtual:

- **Linux / macOS**:
  ```bash
  source .venv/bin/activate
  ```
- **Windows (PowerShell)**:
  ```powershell
  .venv\Scripts\Activate.ps1
  ```

### 2. Instalar as dependências

```bash
pip install -r requirements.txt
```

---

## Variáveis de Ambiente

A classe `Config` (`config.py`) carrega variáveis do arquivo `.env` (via `python-dotenv`) e define valores padrão para desenvolvimento local:

| Variável | Padrão | Descrição |
| --- | --- | --- |
| `FLASK_ENV` | `development` | Ambiente de execução (`development` ou `production`). Em `production`, oculta detalhes de erros `500` e ativa `Secure` / `SameSite=Strict` nos cookies. |
| `SECRET_KEY` | `default_secret_key` | Chave secreta do Flask. **Altere em produção.** |
| `DATABASE_URL` | `sqlite:///app.db` | URI de conexão do SQLAlchemy (por padrão cria o arquivo SQLite em `instance/app.db`). |
| `SESSION_EXPIRATION_SECS` | `2592000` | Tempo de vida da sessão e do cookie `refresh_token` em segundos (padrão: 30 dias). |
| `JWT_SECRET_KEY` | `default_jwt_secret_key` | Chave usada para assinar e verificar os tokens JWT (`HS256`). **Altere em produção.** |
| `JWT_EXPIRATION_SECS` | `900` | Tempo de vida do JWT e do cookie `access_token` em segundos (padrão: 15 minutos). |

Exemplo de `.env` para desenvolvimento ou produção:

```env
FLASK_ENV=development
SECRET_KEY=troque-por-uma-chave-segura
DATABASE_URL=sqlite:///app.db
SESSION_EXPIRATION_SECS=2592000
JWT_SECRET_KEY=troque-por-outra-chave-jwt-segura
JWT_EXPIRATION_SECS=900
```

---

## Como Executar

1. Aplique as migrações no banco de dados:

```bash
python -m flask db upgrade
```

2. Inicie o servidor Flask:

```bash
python -m flask run
```

Ou execute diretamente via `run.py` (com `debug=True`):

```bash
python run.py
```

3. Acesse no navegador:
   - **Aplicação Web**: `http://127.0.0.1:5000/`
   - **Swagger UI (Documentação interativa da API)**: `http://127.0.0.1:5000/api/docs`
   - **Especificação OpenAPI 3.0.3 (JSON)**: `http://127.0.0.1:5000/api/openapi.json`

---

## Documentação da API (Swagger / OpenAPI)

A API está documentada segundo o padrão **OpenAPI 3.0.3**:

- **Arquivo de especificação**: [`app/controllers/api/openapi.json`](app/controllers/api/openapi.json)
- **Endpoint JSON**: `GET /api/openapi.json`
- **Swagger UI**: `GET /api/docs`

> **Dica para testar endpoints autenticados no Swagger UI**: execute primeiro `POST /api/auth/login` (ou cadastre-se em `POST /api/auth/register` e faça login) diretamente na interface do Swagger UI. O template `swagger-ui.html` envia `credentials: "include"`, permitindo que os cookies `HttpOnly` sejam armazenados e reutilizados automaticamente nas rotas protegidas.

### Endpoints da API

Prefixo base: `/api` (`app.url_map.strict_slashes = False`)

| Método | Rota | Autenticação | Descrição |
| --- | --- | --- | --- |
| `POST` | `/api/auth/register` | Pública | Cadastra um novo usuário (`201`). |
| `POST` | `/api/auth/login` | Pública | Autentica o usuário e define cookies `access_token` e `refresh_token` (`200`). |
| `POST` | `/api/auth/logout` | Cookies de sessão | Remove a sessão do banco e limpa os cookies (`200`). |
| `GET` | `/api/auth/status` | Pública | Retorna `{"authenticated": true \| false}` (`200`). |
| `GET` | `/api/my-account` | Cookies de sessão | Retorna `name` e `email` do usuário autenticado (`200`). |
| `PUT` | `/api/my-account/name` | Cookies de sessão | Atualiza o nome do usuário autenticado (`200`). |
| `PUT` | `/api/my-account/email` | Cookies de sessão | Atualiza o e-mail do usuário autenticado (`200`). |
| `PUT` | `/api/my-account/password` | Cookies de sessão | Atualiza a senha mediante validação da senha atual (`200`). |
| `DELETE` | `/api/my-account` | Cookies de sessão | Exclui a conta mediante confirmação da senha e limpa a sessão (`200`). |
| `GET` | `/api/docs` | Pública | Renderiza a interface interativa Swagger UI. |
| `GET` | `/api/openapi.json` | Pública | Retorna a especificação OpenAPI 3.0.3 em JSON. |

### Formato Padrão das Respostas

Todas as respostas JSON são padronizadas por `SuccessResponseDto` e `ErrorResponseDto` (`app/controllers/dtos.py`), omitindo campos nulos:

- **Sucesso (`200` / `201`)**:
  ```json
  {
    "status_code": 200,
    "message": "Usuário atual obtido com sucesso.",
    "data": {
      "name": "Maria Silva",
      "email": "maria@exemplo.com"
    }
  }
  ```
- **Erro de validação (`400`)**:
  ```json
  {
    "status_code": 400,
    "message": "Erro de validação.",
    "errors": {
      "email": ["Email inválido."],
      "password": ["Senha deve ter entre 8 e 128 caracteres."]
    }
  }
  ```
- **Erros de autenticação, conflito ou internos (`401`, `409`, `500`)**:
  ```json
  {
    "status_code": 401,
    "message": "Não autorizado."
  }
  ```

### Regras de Validação

Definidas em `app/controllers/api/schemas/auth_schemas.py` e `app/controllers/api/schemas/user_schemas.py`:

- **Nome (`name`)**: obrigatório, entre 1 e 64 caracteres, não pode conter apenas espaços em branco.
- **E-mail (`email`)**: obrigatório, formato de e-mail válido e único no sistema (`409` caso já esteja em uso).
- **Senha no cadastro (`RegisterSchema.password`)**: obrigatória, 8 a 128 caracteres, com pelo menos 1 letra maiúscula, 1 letra minúscula, 1 dígito e 1 caractere especial dentre `@$!%*?&#^~.,:;+=_-()[]{}<>|\/"'``.
- **Nova senha na atualização (`UpdateUserPasswordSchema.new_password`)**: obrigatória, 8 a 128 caracteres, com pelo menos 1 letra maiúscula, 1 letra minúscula, 1 dígito e 1 caractere especial permitido (`@$!%*?&`), aceitando apenas letras, números e `@$!%*?&`.

### Exemplos de Uso com `curl`

1. **Cadastrar usuário**:
   ```bash
   curl -X POST http://127.0.0.1:5000/api/auth/register \
     -H "Content-Type: application/json" \
     -d '{"name":"Maria Silva","email":"maria@exemplo.com","password":"Senha@123"}'
   ```

2. **Realizar login salvando os cookies de sessão**:
   ```bash
   curl -i -c cookies.txt -X POST http://127.0.0.1:5000/api/auth/login \
     -H "Content-Type: application/json" \
     -d '{"email":"maria@exemplo.com","password":"Senha@123"}'
   ```

3. **Consultar dados da conta autenticada**:
   ```bash
   curl -b cookies.txt http://127.0.0.1:5000/api/my-account
   ```

4. **Atualizar nome do usuário**:
   ```bash
   curl -b cookies.txt -c cookies.txt -X PUT http://127.0.0.1:5000/api/my-account/name \
     -H "Content-Type: application/json" \
     -d '{"name":"Maria Oliveira"}'
   ```

5. **Encerrar sessão (logout)**:
   ```bash
   curl -b cookies.txt -c cookies.txt -X POST http://127.0.0.1:5000/api/auth/logout
   ```

---

## Rotas Web (Interface / Views)

Gerenciadas pelo blueprint `views` (`app/controllers/views/`) e protegidas pelo middleware `views_before_request`:

| Rota | Acesso | Comportamento |
| --- | --- | --- |
| `GET /` | Pública | Página inicial de apresentação (`index.html`). |
| `GET /entrar` | Visitantes | Tela de login (`login.html`). Redireciona para `/inicio` se já autenticado. |
| `GET /cadastro` | Visitantes | Tela de cadastro (`register.html`). Redireciona para `/inicio` se já autenticado. |
| `GET /inicio` | Autenticada | Catálogo e busca de jogos (`home.html`). Redireciona para `/entrar` se não autenticado. |
| `GET /minha-conta` | Autenticada | Perfil e gerenciamento da conta (`my-account.html`). Aceita `?editar=nome`, `?editar=email`, `?editar=senha` e `?excluir`. |
| `GET /jogos/quem-sou-eu` | Autenticada | Jogo *Quem sou eu?* (`who-am-i-game.html`). |
| `GET /jogos/jogo-da-memoria` | Autenticada | Jogo *Memória das Emoções* (`memory-game.html`). |
| `GET /jogos/jogo-das-cores` | Autenticada | Jogo *Jogo das Cores* (`color-game.html`). |
| `GET /jogos/vamos-contar` | Autenticada | Jogo *Vamos Contar* (`count-with-me-game.html`). |

---

## Migrações de Banco de Dados

O projeto utiliza **Flask-Migrate** (Alembic):

```bash
# Aplicar todas as migrações pendentes
python -m flask db upgrade

# Gerar uma nova migração após alterar os modelos em app/models/
python -m flask db migrate -m "descricao da alteracao"

# Reverter a última migração aplicada
python -m flask db downgrade
```
