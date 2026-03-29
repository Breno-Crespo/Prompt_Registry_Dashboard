from sqlalchemy import Column, Integer, String
from database import Base

class Prompt(Base):
    __tablename__ = "prompts"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, index=True)  # Ex: "Extrator de Entidades"
    versao = Column(String)            # Ex: "v1.0"
    texto_prompt = Column(String)      # O prompt em si
    modelo_ia = Column(String)         # Ex: "gemini-1.5-pro", "gpt-4"