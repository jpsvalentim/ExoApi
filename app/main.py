import logging

from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from sqlalchemy.exc import SQLAlchemyError

from app.controllers.usuarios import router as user_router
from app.controllers.projetos import router as projeto_router


logger = logging.getLogger(__name__)


# ==========================================
# CONFIGURACAO DA APLICACAO
# ==========================================

app = FastAPI(
    title="ExoApi",
    description="API REST para gerenciamento de projetos.",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)


# ==========================================
# CONFIGURACAO CORS
# ==========================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)


# ==========================================
# TRATAMENTO GLOBAL DE EXCECOES
# ==========================================

@app.exception_handler(SQLAlchemyError)
async def database_exception_handler(
    request: Request,
    exc: SQLAlchemyError
):

    logger.error(
        "Falha de banco de dados: %s | Metodo: %s",
        type(exc).__name__,
        request.method
    )

    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "detail": "Erro interno ao acessar o banco de dados."
        }
    )


# ==========================================
# REGISTRO DOS CONTROLLERS
# ==========================================

app.include_router(user_router)

app.include_router(projeto_router)


# ==========================================
# ENDPOINTS DO SISTEMA
# ==========================================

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