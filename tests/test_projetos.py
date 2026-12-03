from sqlalchemy import text


PROJETO_EXEMPLO = {
    "Nome": "Sistema de Monitoramento Industrial",
    "Descricao": "Projeto de automacao industrial",
    "Concluido": False
}


# ==========================================
# GET - LISTAR PROJETOS
# ==========================================

def test_listar_projetos_vazio(client):

    response = client.get("/projetos/")

    assert response.status_code == 200
    assert response.json() == []


# ==========================================
# POST - CRIAR PROJETO
# ==========================================

def test_criar_projeto(client):

    response = client.post(
        "/projetos/",
        json=PROJETO_EXEMPLO
    )

    assert response.status_code == 201

    dados = response.json()

    assert "Id" in dados
    assert dados["Nome"] == PROJETO_EXEMPLO["Nome"]
    assert dados["Descricao"] == PROJETO_EXEMPLO["Descricao"]
    assert dados["Concluido"] is False


# ==========================================
# GET - CONSULTAR PROJETO POR ID
# ==========================================

def test_consultar_projeto(client):

    criacao = client.post(
        "/projetos/",
        json=PROJETO_EXEMPLO
    )

    assert criacao.status_code == 201

    projeto_id = criacao.json()["Id"]

    response = client.get(
        f"/projetos/{projeto_id}"
    )

    assert response.status_code == 200
    assert response.json()["Id"] == projeto_id
    assert response.json()["Nome"] == PROJETO_EXEMPLO["Nome"]


# ==========================================
# GET - LISTAR PROJETOS CADASTRADOS
# ==========================================

def test_listar_projetos_cadastrados(client):

    criacao = client.post(
        "/projetos/",
        json=PROJETO_EXEMPLO
    )

    assert criacao.status_code == 201

    response = client.get("/projetos/")

    assert response.status_code == 200
    assert len(response.json()) == 1

    assert response.json()[0]["Id"] == criacao.json()["Id"]


# ==========================================
# PUT - ATUALIZAR PROJETO
# ==========================================

def test_atualizar_projeto(client):

    criacao = client.post(
        "/projetos/",
        json=PROJETO_EXEMPLO
    )

    assert criacao.status_code == 201

    projeto_id = criacao.json()["Id"]

    novos_dados = {
        "Nome": "Sistema Industrial V2",
        "Descricao": "Projeto atualizado",
        "Concluido": True
    }

    response = client.put(
        f"/projetos/{projeto_id}",
        json=novos_dados
    )

    assert response.status_code == 200

    dados = response.json()

    assert dados["Id"] == projeto_id
    assert dados["Nome"] == novos_dados["Nome"]
    assert dados["Descricao"] == novos_dados["Descricao"]
    assert dados["Concluido"] is True


# ==========================================
# GET - PROJETO INEXISTENTE
# ==========================================

def test_consultar_projeto_inexistente(client):

    response = client.get("/projetos/999999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Projeto nao encontrado"


# ==========================================
# PUT - PROJETO INEXISTENTE
# ==========================================

def test_atualizar_projeto_inexistente(client):

    response = client.put(
        "/projetos/999999",
        json=PROJETO_EXEMPLO
    )

    assert response.status_code == 404


# ==========================================
# POST - DADOS INVALIDOS
# ==========================================

def test_criar_projeto_invalido(client):

    dados_invalidos = {
        "Nome": "",
        "Descricao": "Projeto invalido",
        "Concluido": False
    }

    response = client.post(
        "/projetos/",
        json=dados_invalidos
    )

    assert response.status_code == 422


# ==========================================
# VALIDAR PERSISTENCIA NO SQL SERVER
# ==========================================

def test_persistencia_projeto(client, db_session):

    response = client.post(
        "/projetos/",
        json=PROJETO_EXEMPLO
    )

    assert response.status_code == 201

    projeto_id = response.json()["Id"]

    resultado = db_session.execute(
        text("""
            SELECT Nome, Descricao, Concluido
            FROM dbo.Projetos
            WHERE Id = :projeto_id
        """),
        {"projeto_id": projeto_id}
    ).mappings().one()

    assert resultado["Nome"] == PROJETO_EXEMPLO["Nome"]
    assert resultado["Descricao"] == PROJETO_EXEMPLO["Descricao"]
    assert resultado["Concluido"] == False