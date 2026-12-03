from pydantic import (
    BaseModel,
    EmailStr,
    ConfigDict,
    Field,
    field_validator
)


# ==========================================
# SCHEMAS DE PROJETOS
# ==========================================

class ProjetoBase(BaseModel):

    Nome: str = Field(
        min_length=1,
        max_length=150,
        description="Nome do projeto"
    )

    Descricao: str | None = Field(
        default=None,
        max_length=255,
        description="Descricao do projeto"
    )

    Concluido: bool = Field(
        default=False,
        description="Situacao de conclusao do projeto"
    )

    @field_validator("Nome")
    @classmethod
    def validar_nome(cls, valor: str) -> str:

        valor = valor.strip()

        if not valor:
            raise ValueError(
                "O nome do projeto nao pode estar vazio"
            )

        return valor


class ProjetoCreate(ProjetoBase):
    pass


class ProjetoUpdate(ProjetoBase):
    pass


class ProjetoOut(ProjetoBase):

    Id: int

    model_config = ConfigDict(
        from_attributes=True
    )


# ==========================================
# SCHEMAS DE USUARIOS
# ==========================================

class UsuarioCreate(BaseModel):

    model_config = ConfigDict(extra="forbid")

    Email: EmailStr = Field(
        max_length=255,
        description="Email do usuario"
    )

    Senha: str = Field(
        min_length=8,
        max_length=72,
        description="Senha do usuario"
    )

    @field_validator("Senha")
    @classmethod
    def validar_senha(cls, valor: str) -> str:

        if len(valor.encode("utf-8")) > 72:
            raise ValueError(
                "A senha nao pode ultrapassar 72 bytes"
            )

        return valor


class UsuarioLogin(BaseModel):

    Email: EmailStr
    Senha: str


# ==========================================
# SCHEMAS DE RESPOSTAS
# ==========================================

class TokenOut(BaseModel):

    access_token: str
    token_type: str


class MensagemOut(BaseModel):

    message: str


class ErroOut(BaseModel):

    detail: str
