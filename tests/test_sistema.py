def test_home(client):

    response = client.get("/")

    assert response.status_code == 200

    dados = response.json()

    assert dados["aplicacao"] == "ExoApi"
    assert dados["versao"] == "1.0.0"


def test_health(client):

    response = client.get("/health")

    assert response.status_code == 200

    assert response.json() == {
        "status": "online"
    }


def test_documentacao_swagger(client):

    response = client.get("/docs")

    assert response.status_code == 200


def test_documentacao_openapi(client):

    response = client.get("/openapi.json")

    assert response.status_code == 200

    dados = response.json()

    assert dados["info"]["title"] == "ExoApi"

    assert "/projetos/" in dados["paths"]

    assert "/usuarios/login" in dados["paths"]


def test_rota_inexistente(client):

    response = client.get("/rota-inexistente")

    assert response.status_code == 404


def test_documentacao_status_http(client):

    response = client.get("/openapi.json")

    assert response.status_code == 200

    paths = response.json()["paths"]

    contratos = [
        ("/projetos/", "get", {"200", "500"}),

        ("/projetos/", "post", {"201", "422", "500"}),

        (
            "/projetos/{projeto_id}",
            "get",
            {"200", "404", "422", "500"}
        ),

        (
            "/projetos/{projeto_id}",
            "put",
            {"200", "404", "422", "500"}
        ),

        (
            "/projetos/{projeto_id}",
            "delete",
            {"204", "401", "403", "404", "422", "500"}
        ),

        (
            "/usuarios/register",
            "post",
            {"201", "409", "422", "500"}
        ),

        (
            "/usuarios/login",
            "post",
            {"200", "401", "422", "500"}
        )
    ]

    for rota, metodo, status_esperados in contratos:

        respostas = paths[rota][metodo]["responses"]

        assert status_esperados.issubset(
            respostas.keys()
        )


def test_documentacao_seguranca_delete(client):

    response = client.get("/openapi.json")

    assert response.status_code == 200

    dados = response.json()

    seguranca = dados["components"]["securitySchemes"]

    assert "OAuth2PasswordBearer" in seguranca

    delete = dados["paths"]["/projetos/{projeto_id}"]["delete"]

    assert {
        "OAuth2PasswordBearer": []
    } in delete["security"]


def test_documentacao_delete_sem_conteudo(client):

    response = client.get("/openapi.json")

    assert response.status_code == 200

    respostas = response.json()["paths"][
        "/projetos/{projeto_id}"
    ]["delete"]["responses"]

    assert "204" in respostas

    assert not respostas["204"].get("content")