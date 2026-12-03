-- ==========================================
-- EXOAPI - MIGRACAO RBAC
-- ==========================================

ALTER TABLE dbo.Usuarios
ADD Perfil VARCHAR(20) NOT NULL
    CONSTRAINT DF_Usuarios_Perfil DEFAULT ('USER');

GO

ALTER TABLE dbo.Usuarios
ADD CONSTRAINT CK_Usuarios_Perfil
CHECK (Perfil IN ('USER', 'ADMIN'));

GO