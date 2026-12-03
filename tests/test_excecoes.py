from sqlalchemy.exc import SQLAlchemyError

from app.controllers import projetos


def test_erro_interno_banco(client, monkeypatch):

    def simular_falha(db):

        raise SQLAlchemyError(
            "Falha simulada no banco de dados"
        )

    monkeypatch.setattr(
        projetos,
        "get_projetos",
        simular_falha
    )

    response = client.get("/projetos/")

    assert response.status_code == 500

    assert response.json() == {
        "detail": "Erro interno ao acessar o banco de dados."
    }

    assert "Falha simulada" not in response.text