# Backend - PE Webstandard

API REST desenvolvida com FastAPI. O backend usa MySQL para armazenar os dados e
carrega as configurações de conexão do arquivo `.env` na raiz do repositório.

## Requisitos

- Python 3.10 ou superior
- MySQL 8.0 (pode ser iniciado com Docker Compose)

## Instalação

Execute os comandos a partir da raiz do repositório:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

O arquivo `requirements.txt` contém as dependências Python da aplicação,
incluindo FastAPI, Uvicorn e o conector MySQL.

## Configuração do banco

Crie ou ajuste o arquivo `.env` na raiz do repositório (ao lado de
`docker-compose.yml`). Não versionar esse arquivo: ele pode conter credenciais.

```dotenv
MYSQL_ROOT_PASSWORD=<senha-do-root-mysql>
DB_NAME=<nome-do-banco>
DB_HOST=127.0.0.1
DB_PORT=3306
DB_USER=root
DB_PASSWORD=<senha-do-root-mysql>
```

O Compose usa `MYSQL_ROOT_PASSWORD` e `DB_NAME` para iniciar o MySQL. A API usa
`DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD` e `DB_NAME`; `DB_PORT` é opcional
e, se omitido, assume `3306`. Se usar um usuário MySQL diferente de `root`,
configure-o no MySQL e informe suas credenciais em `DB_USER` e `DB_PASSWORD`.

Inicie o banco na raiz do repositório:

```powershell
docker compose up -d mysql
```

O `docker-compose.yml` inicia somente o servidor MySQL; a API é executada
separadamente. O repositório não contém scripts de criação ou migração do
schema. Antes de usar os endpoints, crie/carregue no banco as tabelas esperadas
pela aplicação: `admin`, `usuarios`, `dados_usuarios`, `interessados` e
`atendimento`.

## Executar a API

Com o ambiente virtual ativado e o MySQL configurado e iniciado, execute da
raiz do repositório:

```powershell
python -m uvicorn backend.main:app --reload
```

A API ficará disponível em `http://127.0.0.1:8000`. A documentação interativa do
FastAPI fica em `http://127.0.0.1:8000/docs` (e a alternativa em
`http://127.0.0.1:8000/redoc`).

Para parar a API, use `Ctrl+C`. Para parar o banco iniciado pelo Compose:

```powershell
docker compose down
```

## Organização

- `main.py`: cria a aplicação FastAPI e registra as rotas.
- `app/routers/`: endpoints e schemas de validação.
- `app/service/`: lógica de serviço.
- `app/repositories/`: operações de acesso a dados.
- `database.py`: configuração e conexão com MySQL.
