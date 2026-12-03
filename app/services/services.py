from passlib.context import CryptContext
import jwt

from datetime import datetime, timedelta, timezone
from fastapi import HTTPException, status

from app.repositories import get_usuario_por_email
from app.core.config import SECRET_KEY


ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


# Gerar hash da senha
def hash_password(senha: str) -> str:
    return pwd_context.hash(senha)


# Verificar senha
def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)


# Gerar token JWT
def create_access_token(
    data: dict,
    expires_delta: timedelta | None = None
) -> str:

    to_encode = data.copy()

    if expires_delta is None:
        expires_delta = timedelta(
            minutes=ACCESS_TOKEN_EXPIRE_MINUTES
        )

    expire = datetime.now(timezone.utc) + expires_delta

    to_encode.update({"exp": expire})

    return jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )


# Autenticar usuario
def authenticate_user(db, email: str, senha: str):

    user = get_usuario_por_email(db, email)

    if not user or not verify_password(senha, user.Senha):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciais invalidas",
            headers={"WWW-Authenticate": "Bearer"}
        )

    return user


# Validar token JWT
def verify_access_token(token: str) -> str:

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM],
            options={"require": ["exp", "sub"]}
        )

        email = payload.get("sub")

        if not isinstance(email, str) or not email.strip():
            raise jwt.InvalidTokenError("Subject invalido")

        return email

    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token expirado",
            headers={"WWW-Authenticate": "Bearer"}
        )

    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token invalido",
            headers={"WWW-Authenticate": "Bearer"}
        )


# Recuperar usuario autenticado
def get_authenticated_user(db, token: str):

    email = verify_access_token(token)

    user = get_usuario_por_email(db, email)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuario nao encontrado",
            headers={"WWW-Authenticate": "Bearer"}
        )

    return user

# Verificar permissao administrativa
def authorize_admin(db, token: str):

    user = get_authenticated_user(db, token)

    if user.Perfil != "ADMIN":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Usuario sem permissao administrativa"
        )

    return user

