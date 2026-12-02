##########

from fastapi import FastAPI, status

# Configuracao principal da API
app = FastAPI(
    title="ExoApi",
    description="API REST para gerenciamento de projetos.",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)


@app.get(
    "/",
    tags=["Sistema"],
    summary="Pagina inicial da API",
    status_code=status.HTTP_200_OK
)
def home():
    return {
        "aplicacao": "ExoApi",
        "mensagem": "API de gerenciamento de projetos",
        "versao": "1.0.0"
    }


@app.get(
    "/health",
    tags=["Sistema"],
    summary="Verificar disponibilidade da API",
    status_code=status.HTTP_200_OK
)
def health():
    return {
        "status": "online"
    }
