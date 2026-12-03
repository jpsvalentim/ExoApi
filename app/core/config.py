import os

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from urllib.parse import quote_plus
from dotenv import load_dotenv


# Carregar variaveis de ambiente
load_dotenv()


# Configuracoes de seguranca JWT
SECRET_KEY = os.getenv("SECRET_KEY")

if not SECRET_KEY or len(SECRET_KEY.encode("utf-8")) < 32:
    raise RuntimeError(
        "SECRET_KEY ausente ou inferior a 32 bytes."
    )


# Configuracoes do SQL Server
DRIVER = os.getenv("ODBC_DRIVER")
SERVER = os.getenv("SQL_SERVER")
DATABASE = os.getenv("SQL_DATABASE")


# Validar configuracoes do banco
if not all([DRIVER, SERVER, DATABASE]):
    raise RuntimeError(
        "Configuracoes do SQL Server incompletas."
    )


# Montar string de conexao ODBC
connection_str = quote_plus(
    f"DRIVER={DRIVER};"
    f"SERVER={SERVER};"
    f"DATABASE={DATABASE};"
    f"Trusted_Connection=yes;"
    f"Encrypt=yes;"
    f"TrustServerCertificate=yes;"
)


# Criar engine do SQLAlchemy
engine = create_engine(
    f"mssql+pyodbc:///?odbc_connect={connection_str}",
    echo=False,
    hide_parameters=True,
    pool_pre_ping=True
)

# Configurar sessoes
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# Classe base dos modelos ORM
Base = declarative_base()