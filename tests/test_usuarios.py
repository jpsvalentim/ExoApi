from sqlalchemy import text

from app.services import verify_password


USUARIO_EXEMPLO = {
    "Email": "usuario@exoapi.com",
    "Senha": "Usuario@123"
}


# ==========================================
# CADASTRAR USUARIO
# ==========================================

def test_cadastrar_usuario(client):

    response = client.post(
        "/usuarios/register",
        json=USUARIO_EXEMPLO
    )

    assert response.status_code == 201

    assert "message" in response.json()

    assert "Senha" not in response.json()


# ==========================================
# IMPEDIR EMAIL DUPLICADO
# ==========================================

def test_cadastrar_email_duplicado(client):

    primeira_resposta = client.post(
        "/usuarios/register",
        json=USUARIO_EXEMPLO
    )

    assert primeira_resposta.status_code == 201

    segunda_resposta = client.post(
        "/usuarios/register",
        json=USUARIO_EXEMPLO
    )

    assert segunda_resposta.status_code == 409

    assert segunda_resposta.json()["detail"] == "Email ja cadastrado"


# ==========================================
# VALIDAR EMAIL
# ==========================================

def test_cadastrar_email_invalido(client):

    response = client.post(
        "/usuarios/register",
        json={
            "Email": "email-invalido",
            "Senha": "Usuario@123"
        }
    )

    assert response.status_code == 422


# ==========================================
# VALIDAR SENHA
# ==========================================

def test_cadastrar_senha_invalida(client):

    response = client.post(
        "/usuarios/register",
        json={
            "Email": "usuario@exoapi.com",
            "Senha": "123"
        }
    )

    assert response.status_code == 422


# ==========================================
# VERIFICAR HASH DA SENHA
# ==========================================

def test_senha_armazenada_com_hash(client, db_session):

    response = client.post(
        "/usuarios/register",
        json=USUARIO_EXEMPLO
    )

    assert response.status_code == 201

    senha_armazenada = db_session.execute(
        text("""
            SELECT Senha
            FROM dbo.Usuarios
            WHERE Email = :email
        """),
        {"email": USUARIO_EXEMPLO["Email"]}
    ).scalar_one()

    assert senha_armazenada != USUARIO_EXEMPLO["Senha"]

    assert verify_password(
        USUARIO_EXEMPLO["Senha"],
        senha_armazenada
    )


# ==========================================
# VERIFICAR PERFIL PADRAO
# ==========================================

def test_perfil_padrao_usuario(client, db_session):

    response = client.post(
        "/usuarios/register",
        json=USUARIO_EXEMPLO
    )

    assert response.status_code == 201

    perfil = db_session.execute(
        text("""
            SELECT Perfil
            FROM dbo.Usuarios
            WHERE Email = :email
        """),
        {"email": USUARIO_EXEMPLO["Email"]}
    ).scalar_one()

    assert perfil == "USER"


# ==========================================
# IMPEDIR CADASTRO COMO ADMINISTRADOR
# ==========================================

def test_impedir_cadastro_admin(client):

    response = client.post(
        "/usuarios/register",
        json={
            **USUARIO_EXEMPLO,
            "Perfil": "ADMIN"
        }
    )

    assert response.status_code == 422


# ==========================================
# LOGIN COM CREDENCIAIS VALIDAS
# ==========================================

def test_login_valido(client):

    cadastro = client.post(
        "/usuarios/register",
        json=USUARIO_EXEMPLO
    )

    assert cadastro.status_code == 201

    response = client.post(
        "/usuarios/login",
        data={
            "username": USUARIO_EXEMPLO["Email"],
            "password": USUARIO_EXEMPLO["Senha"]
        }
    )

    assert response.status_code == 200

    dados = response.json()

    assert "access_token" in dados
    assert dados["access_token"]
    assert dados["token_type"] == "bearer"


# ==========================================
# LOGIN COM SENHA INCORRETA
# ==========================================

def test_login_senha_incorreta(client):

    cadastro = client.post(
        "/usuarios/register",
        json=USUARIO_EXEMPLO
    )

    assert cadastro.status_code == 201

    response = client.post(
        "/usuarios/login",
        data={
            "username": USUARIO_EXEMPLO["Email"],
            "password": "SenhaErrada123"
        }
    )

    assert response.status_code == 401


# ==========================================
# LOGIN COM USUARIO INEXISTENTE
# ==========================================

def test_login_usuario_inexistente(client):

    response = client.post(
        "/usuarios/login",
        data={
            "username": "inexistente@exoapi.com",
            "password": "Usuario@123"
        }
    )

    assert response.status_code == 401