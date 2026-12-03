from sqlalchemy import text


def test_conexao_banco_testes(db_session):

    resultado = db_session.execute(
        text("SELECT 1")
    ).scalar_one()

    assert resultado == 1


def test_banco_correto(db_session):

    banco = db_session.execute(
        text("SELECT DB_NAME()")
    ).scalar_one()

    assert banco == "Chapter_Test"


def test_tabelas_existentes(db_session):

    resultado = db_session.execute(
        text("""
            SELECT TABLE_NAME
            FROM INFORMATION_SCHEMA.TABLES
            WHERE TABLE_SCHEMA = 'dbo'
              AND TABLE_TYPE = 'BASE TABLE'
        """)
    )

    tabelas = {linha[0] for linha in resultado}

    assert "Projetos" in tabelas
    assert "Usuarios" in tabelas


def test_coluna_perfil_existente(db_session):

    resultado = db_session.execute(
        text("""
            SELECT COLUMN_NAME
            FROM INFORMATION_SCHEMA.COLUMNS
            WHERE TABLE_SCHEMA = 'dbo'
              AND TABLE_NAME = 'Usuarios'
              AND COLUMN_NAME = 'Perfil'
        """)
    ).scalar_one_or_none()

    assert resultado == "Perfil"


def test_api_utiliza_banco_testes(client, db_session):

    quantidade = db_session.execute(
        text("SELECT COUNT(*) FROM dbo.Projetos")
    ).scalar_one()

    response = client.get("/projetos/")

    assert response.status_code == 200
    assert len(response.json()) == quantidade