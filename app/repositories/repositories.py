from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from app.models import Projeto, Usuario


# ==========================================
# GERENCIAMENTO DE TRANSACOES
# ==========================================

def commit_transaction(db: Session):

    try:
        db.commit()

    except SQLAlchemyError:
        db.rollback()
        raise


# ==========================================
# REPOSITORY DE PROJETOS
# ==========================================

# Listar projetos
def get_projetos(db: Session):

    return db.query(Projeto).order_by(Projeto.Id).all()


# Buscar projeto por ID
def get_projeto(db: Session, projeto_id: int):

    return db.query(Projeto).filter(
        Projeto.Id == projeto_id
    ).first()


# Cadastrar projeto
def create_projeto(db: Session, projeto_data):

    db_projeto = Projeto(
        **projeto_data.model_dump()
    )

    db.add(db_projeto)

    commit_transaction(db)

    db.refresh(db_projeto)

    return db_projeto


# Atualizar projeto
def update_projeto(
    db: Session,
    projeto_id: int,
    update_data
):

    projeto = get_projeto(db, projeto_id)

    if not projeto:
        return None

    for key, value in update_data.model_dump().items():
        setattr(projeto, key, value)

    commit_transaction(db)

    db.refresh(projeto)

    return projeto


# Excluir projeto
def delete_projeto(db: Session, projeto_id: int):

    projeto = get_projeto(db, projeto_id)

    if not projeto:
        return None

    db.delete(projeto)

    commit_transaction(db)

    return projeto


# ==========================================
# REPOSITORY DE USUARIOS
# ==========================================

# Buscar usuario por email
def get_usuario_por_email(db: Session, email: str):

    return db.query(Usuario).filter(
        Usuario.Email == email
    ).first()


# Cadastrar usuario
def create_usuario(db: Session, usuario_data):

    db_usuario = Usuario(
        **usuario_data.model_dump(),
        Perfil="USER"
    )

    db.add(db_usuario)

    commit_transaction(db)

    db.refresh(db_usuario)

    return db_usuario