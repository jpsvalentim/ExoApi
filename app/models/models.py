from sqlalchemy import Column, Integer, String, Boolean
from app.core.config import Base


class Projeto(Base):

    __tablename__ = "Projetos"

    Id = Column(Integer, primary_key=True, index=True)
    Nome = Column(String(150), nullable=False)
    Descricao = Column(String(255))
    Concluido = Column(Boolean, default=False)


class Usuario(Base):

    __tablename__ = "Usuarios"

    Id = Column(Integer, primary_key=True, index=True)

    Email = Column(
        String(255),
        unique=True,
        index=True,
        nullable=False
    )

    Senha = Column(
        String(120),
        nullable=False
    )

    Perfil = Column(
        String(20),
        nullable=False,
        default="USER",
        server_default="USER"
    )