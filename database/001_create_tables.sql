-- ==========================================
-- EXOAPI - ESTRUTURA INICIAL DO BANCO
-- ==========================================

CREATE TABLE dbo.Projetos (
    Id INT IDENTITY(1,1) NOT NULL,
    Nome VARCHAR(150) NOT NULL,
    Descricao VARCHAR(255) NULL,
    Concluido BIT NOT NULL DEFAULT (0),

    CONSTRAINT PK_Projetos PRIMARY KEY (Id)
);

GO

CREATE TABLE dbo.Usuarios (
    Id INT IDENTITY(1,1) NOT NULL,
    Email VARCHAR(255) NOT NULL,
    Senha VARCHAR(120) NOT NULL,

    CONSTRAINT PK_Usuarios PRIMARY KEY (Id),
    CONSTRAINT UQ_Usuarios_Email UNIQUE (Email)
);

GO