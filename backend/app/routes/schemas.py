from pydantic import BaseModel, Field

class Criar_usuario(BaseModel):
    nome: str = Field(min_length=1, max_length=100)
    email: str = Field(min_length=1, max_length=150)
    senha: str = Field(min_length=1, max_length=255)
    telefone: str = Field(min_length=1, max_length=20)
    preferencias: str = Field(min_length=1, max_length=255)

class Atualizar_usuario(BaseModel):
    nome: str = Field(min_length=1, max_length=255)
    email: str = Field(min_length=1, max_length=255)
    senha: str = Field(min_length=1, max_length=255) 
    telefone: str = Field(min_length=1, max_length=15)
    preferencias: str 

class Login_usuario(BaseModel):
    email: str = Field(min_length=1, max_length=255)
    senha: str = Field(min_length=1, max_length=255)

class Envia_interesse(BaseModel):
    id_usuario: int 
    descricao: str = Field(min_length=1, max_length=500)

class Atualiza_interesse(BaseModel):
    id_usuario: int
    id_interessado: int
    status_interesse: str
    resultado: str = Field(min_length=1, max_length=255)

