import pytest

from pathlib import Path
from urllib.parse import quote_plus

from dotenv import dotenv_values
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from fastapi.testclient import TestClient

from app.main import app
from app.controllers.projetos import get_db as get_projetos_db
from app.controllers.usuarios import get_db as get_usuarios_db


# ==========================================
# CONFIGURACAO DO AMBIENTE DE TESTES
# ==========================================

ROOT_DIR = Path(__file__).resolve().parents[1]

test_config = dotenv_values(ROOT_DIR / ".env.test")

DRIVER = test_config.get("ODBC_DRIVER")
SERVER = test_config.get("SQL_SERVER")
DATABASE = test_config.get("SQL_DATABASE")


# ==========================================
# PROTECAO DO BANCO DE DESENVOLVIMENTO
# ==========================================

if DATABASE != "Chapter_Test":
    raise RuntimeError(
        "Os testes devem utilizar exclusivamente Chapter_Test."
    )

if not DRIVER or not SERVER:
    raise RuntimeError(
        "Configuracao do banco de testes incompleta."
    )


# ==========================================
# CONEXAO COM O SQL SERVER
# ==========================================

connection_str = quote_plus(
    f"DRIVER={DRIVER};"
    f"SERVER={SERVER};"
    f"DATABASE={DATABASE};"
    f"Trusted_Connection=yes;"
    f"Encrypt=yes;"
    f"TrustServerCertificate=yes;"
)

test_engine = create_engine(
    f"mssql+pyodbc:///?odbc_connect={connection_str}",
    echo=False,
    hide_parameters=True
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=test_engine
)


# ==========================================
# VALIDACAO DA CONEXAO REAL
# ==========================================

def verificar_banco(connection):

    banco_atual = connection.execute(
        text("SELECT DB_NAME()")
    ).scalar_one()

    if banco_atual != "Chapter_Test":
        raise RuntimeError(
            f"Banco de testes incorreto: {banco_atual}"
        )


# ==========================================
# SUBSTITUICAO DA DEPENDENCIA
# ==========================================

def override_get_db():

    db = TestingSessionLocal()

    try:
        verificar_banco(db)
        yield db

    finally:
        db.close()


# ==========================================
# FIXTURE DE BANCO DE DADOS
# ==========================================

@pytest.fixture
def db_session():

    db = TestingSessionLocal()

    try:
        verificar_banco(db)
        yield db

    finally:
        db.close()


# ==========================================
# FIXTURE DO CLIENTE HTTP
# ==========================================

@pytest.fixture
def client():

    app.dependency_overrides[get_projetos_db] = override_get_db

    app.dependency_overrides[get_usuarios_db] = override_get_db

    try:

        with TestClient(app) as test_client:
            yield test_client

    finally:

        app.dependency_overrides.clear()

# ==========================================
# LIMPEZA AUTOMATICA DO BANCO DE TESTES
# ==========================================

def limpar_banco():

    with test_engine.begin() as connection:

        verificar_banco(connection)

        connection.execute(
            text("DELETE FROM dbo.Projetos")
        )

        connection.execute(
            text("DELETE FROM dbo.Usuarios")
        )


@pytest.fixture(autouse=True)
def isolamento_banco():

    limpar_banco()

    try:
        yield

    finally:
        limpar_banco()


# ==========================================
# ISOLAMENTO DA CHAVE JWT
# ==========================================

@pytest.fixture(autouse=True)
def configurar_jwt_testes(monkeypatch):

    from app.services import services

    secret_key = test_config.get("SECRET_KEY")

    if not secret_key:
        raise RuntimeError(
            "SECRET_KEY de testes nao configurada."
        )

    if len(secret_key.encode("utf-8")) < 32:
        raise RuntimeError(
            "SECRET_KEY de testes muito curta."
        )

    monkeypatch.setattr(
        services,
        "SECRET_KEY",
        secret_key
    )


# ==========================================
# USUARIOS E TOKENS PARA TESTES
# ==========================================

@pytest.fixture
def token_usuario(client):

    cadastro = client.post(
        "/usuarios/register",
        json={
            "Email": "usuario@exoapi.com",
            "Senha": "Usuario@123"
        }
    )

    assert cadastro.status_code == 201

    login = client.post(
        "/usuarios/login",
        data={
            "username": "usuario@exoapi.com",
            "password": "Usuario@123"
        }
    )

    assert login.status_code == 200

    return login.json()["access_token"]


@pytest.fixture
def token_admin(client):

    cadastro = client.post(
        "/usuarios/register",
        json={
            "Email": "admin@exoapi.com",
            "Senha": "Admin@123"
        }
    )

    assert cadastro.status_code == 201

    with test_engine.begin() as connection:

        verificar_banco(connection)

        connection.execute(
            text("""
                UPDATE dbo.Usuarios
                SET Perfil = 'ADMIN'
                WHERE Email = :email
            """),
            {"email": "admin@exoapi.com"}
        )

    login = client.post(
        "/usuarios/login",
        data={
            "username": "admin@exoapi.com",
            "password": "Admin@123"
        }
    )

    assert login.status_code == 200

    return login.json()["access_token"]


@pytest.fixture
def projeto_id(client):

    response = client.post(
        "/projetos/",
        json={
            "Nome": "Projeto para teste de seguranca",
            "Descricao": "Registro temporario",
            "Concluido": False
        }
    )

    assert response.status_code == 201

    return response.json()["Id"]



