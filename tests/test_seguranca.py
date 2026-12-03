from datetime import timedelta

from app.services import create_access_token


# ==========================================
# DELETE SEM AUTENTICACAO
# ==========================================

def test_delete_sem_token(client, projeto_id):

    response = client.delete(
        f"/projetos/{projeto_id}"
    )

    assert response.status_code == 401

    consulta = client.get(
        f"/projetos/{projeto_id}"
    )

    assert consulta.status_code == 200


# ==========================================
# DELETE COM TOKEN INVALIDO
# ==========================================

def test_delete_token_invalido(client, projeto_id):

    response = client.delete(
        f"/projetos/{projeto_id}",
        headers={
            "Authorization": "Bearer token-invalido"
        }
    )

    assert response.status_code == 401

    consulta = client.get(
        f"/projetos/{projeto_id}"
    )

    assert consulta.status_code == 200


# ==========================================
# DELETE COM TOKEN EXPIRADO
# ==========================================

def test_delete_token_expirado(client, projeto_id):

    token = create_access_token(
        data={"sub": "admin@exoapi.com"},
        expires_delta=timedelta(minutes=-1)
    )

    response = client.delete(
        f"/projetos/{projeto_id}",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 401

    assert response.json()["detail"] == "Token expirado"

    consulta = client.get(
        f"/projetos/{projeto_id}"
    )

    assert consulta.status_code == 200


# ==========================================
# DELETE COM USUARIO SEM PERMISSAO
# ==========================================

def test_delete_usuario_comum(
    client,
    projeto_id,
    token_usuario
):

    response = client.delete(
        f"/projetos/{projeto_id}",
        headers={
            "Authorization": f"Bearer {token_usuario}"
        }
    )

    assert response.status_code == 403

    consulta = client.get(
        f"/projetos/{projeto_id}"
    )

    assert consulta.status_code == 200


# ==========================================
# DELETE COM ADMINISTRADOR
# ==========================================

def test_delete_admin(
    client,
    projeto_id,
    token_admin
):

    response = client.delete(
        f"/projetos/{projeto_id}",
        headers={
            "Authorization": f"Bearer {token_admin}"
        }
    )

    assert response.status_code == 204

    assert response.content == b""

    consulta = client.get(
        f"/projetos/{projeto_id}"
    )

    assert consulta.status_code == 404


# ==========================================
# DELETE DE PROJETO INEXISTENTE
# ==========================================

def test_delete_projeto_inexistente(
    client,
    token_admin
):

    response = client.delete(
        "/projetos/999999",
        headers={
            "Authorization": f"Bearer {token_admin}"
        }
    )

    assert response.status_code == 404


# ==========================================
# TOKEN DE USUARIO INEXISTENTE
# ==========================================

def test_token_usuario_inexistente(
    client,
    projeto_id
):

    token = create_access_token(
        data={
            "sub": "inexistente@exoapi.com"
        }
    )

    response = client.delete(
        f"/projetos/{projeto_id}",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 401

    consulta = client.get(
        f"/projetos/{projeto_id}"
    )

    assert consulta.status_code == 200