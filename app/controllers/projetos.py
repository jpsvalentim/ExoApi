from typing import List

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    Response,
    status
)

from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.schemas import (
    ProjetoCreate,
    ProjetoUpdate,
    ProjetoOut,
    ErroOut
)

from app.repositories import (
    get_projetos,
    get_projeto,
    create_projeto,
    update_projeto,
    delete_projeto
)

from app.services import authorize_admin
from app.core.config import SessionLocal


# ==========================================
# CONFIGURACAO DO ROUTER
# ==========================================

router = APIRouter(
    prefix="/projetos",
    tags=["Projetos"],
    responses={
        500: {
            "model": ErroOut,
            "description": "Erro interno no banco de dados"
        }
    }
)

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="usuarios/login"
)


# ==========================================
# DEPENDENCIA DE BANCO DE DADOS
# ==========================================

def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# ==========================================
# DEPENDENCIA DE AUTORIZACAO
# ==========================================

def require_admin(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):

    return authorize_admin(db, token)


# ==========================================
# GET - LISTAR PROJETOS
# ==========================================

@router.get(
    "/",
    response_model=List[ProjetoOut],
    status_code=status.HTTP_200_OK,
    summary="Listar projetos",
    description="Retorna todos os projetos cadastrados."
)
def listar_projetos(
    db: Session = Depends(get_db)
):

    return get_projetos(db)


# ==========================================
# GET - CONSULTAR PROJETO
# ==========================================

@router.get(
    "/{projeto_id}",
    response_model=ProjetoOut,
    status_code=status.HTTP_200_OK,
    summary="Consultar projeto por ID",
    description="Retorna um projeto pelo seu identificador.",
    responses={
        404: {
            "model": ErroOut,
            "description": "Projeto nao encontrado"
        }
    }
)
def consultar_projeto(
    projeto_id: int,
    db: Session = Depends(get_db)
):

    projeto = get_projeto(db, projeto_id)

    if not projeto:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Projeto nao encontrado"
        )

    return projeto


# ==========================================
# POST - CRIAR PROJETO
# ==========================================

@router.post(
    "/",
    response_model=ProjetoOut,
    status_code=status.HTTP_201_CREATED,
    summary="Cadastrar projeto",
    description="Cria um novo projeto no banco de dados."
)
def cadastrar_projeto(
    projeto: ProjetoCreate,
    db: Session = Depends(get_db)
):

    return create_projeto(db, projeto)


# ==========================================
# PUT - ATUALIZAR PROJETO
# ==========================================

@router.put(
    "/{projeto_id}",
    response_model=ProjetoOut,
    status_code=status.HTTP_200_OK,
    summary="Atualizar projeto",
    description="Substitui os dados editaveis de um projeto.",
    responses={
        404: {
            "model": ErroOut,
            "description": "Projeto nao encontrado"
        }
    }
)
def atualizar_projeto(
    projeto_id: int,
    projeto: ProjetoUpdate,
    db: Session = Depends(get_db)
):

    resultado = update_projeto(
        db,
        projeto_id,
        projeto
    )

    if not resultado:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Projeto nao encontrado"
        )

    return resultado


# ==========================================
# DELETE - EXCLUIR PROJETO
# ==========================================

@router.delete(
    "/{projeto_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    response_class=Response,
    summary="Excluir projeto",
    description=(
        "Exclui permanentemente um projeto. "
        "Requer autenticacao JWT e perfil ADMIN."
    ),
    dependencies=[Depends(require_admin)],
    responses={
        401: {
            "model": ErroOut,
            "description": "Autenticacao ausente ou invalida"
        },
        403: {
            "model": ErroOut,
            "description": "Usuario sem permissao administrativa"
        },
        404: {
            "model": ErroOut,
            "description": "Projeto nao encontrado"
        }
    }
)
def excluir_projeto(
    projeto_id: int,
    db: Session = Depends(get_db)
):

    resultado = delete_projeto(
        db,
        projeto_id
    )

    if not resultado:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Projeto nao encontrado"
        )

    return Response(
        status_code=status.HTTP_204_NO_CONTENT
    )