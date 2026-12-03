from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status
)

from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.schemas import (
    UsuarioCreate,
    TokenOut,
    MensagemOut,
    ErroOut
)

from app.repositories import (
    create_usuario,
    get_usuario_por_email
)

from app.services import (
    hash_password,
    authenticate_user,
    create_access_token
)

from app.core.config import SessionLocal


router = APIRouter(
    prefix="/usuarios",
    tags=["Usuarios"],
    responses={
        500: {
            "model": ErroOut,
            "description": "Erro interno no banco de dados"
        }
    }
)


# Dependencia de banco de dados
def get_db():

    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


# Cadastro de usuario
@router.post(
    "/register",
    response_model=MensagemOut,
    status_code=status.HTTP_201_CREATED,
    summary="Cadastrar usuario",
    responses={
        409: {
            "model": ErroOut,
            "description": "Email ja cadastrado"
        }
    }
)
def register(
    usuario: UsuarioCreate,
    db: Session = Depends(get_db)
):

    usuario_existente = get_usuario_por_email(
        db,
        usuario.Email
    )

    if usuario_existente:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email ja cadastrado"
        )

    usuario_data = usuario.model_copy(
        update={
            "Senha": hash_password(usuario.Senha)
        }
    )

    try:
        new_user = create_usuario(
            db,
            usuario_data
        )

    except IntegrityError:

        if get_usuario_por_email(db, usuario.Email):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email ja cadastrado"
            )

        raise

    return {
        "message": f"Usuario {new_user.Email} criado com sucesso."
    }


# Autenticacao de usuario
@router.post(
    "/login",
    response_model=TokenOut,
    summary="Autenticar usuario e gerar token JWT",
    responses={
        401: {
            "model": ErroOut,
            "description": "Credenciais invalidas"
        }
    }
)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):

    user = authenticate_user(
        db,
        form_data.username,
        form_data.password
    )

    token = create_access_token(
        data={"sub": user.Email}
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }
