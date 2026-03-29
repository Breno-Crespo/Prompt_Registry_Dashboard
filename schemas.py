from pydantic import BaseModel

# Classe base com os campos que esperamos receber do usuário
class PromptBase(BaseModel):
    nome: str
    versao: str
    texto_prompt: str
    modelo_ia: str

# Usado para criar (herda a base)
class PromptCreate(PromptBase):
    pass

# Usado para devolver a resposta (inclui o ID gerado pelo banco)
class PromptResponse(PromptBase):
    id: int

    class Config:
        from_attributes = True  # Permite ler dados do SQLAlchemy