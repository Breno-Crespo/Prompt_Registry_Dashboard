from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from database import engine, Base, SessionLocal
import models
import schemas
import os
import time
from dotenv import load_dotenv
import google.generativeai as genai
from pydantic import BaseModel

app = FastAPI(
    title="Prompt Registry API",
    description="API para testar e versionar prompts de IA",
    version="0.1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500", 
        "http://localhost:5500"],  # Permite que qualquer frontend converse com a API
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Carrega as variáveis do arquivo .env
load_dotenv()

# Configura a IA com a sua chave
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Cria as tabelas
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Prompt Registry API",
    description="API para testar e versionar prompts de IA",
    version="0.1.0"
)

# Função para abrir e fechar a conexão com o banco a cada pedido
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def read_root():
    return {"status": "ok", "mensagem": "API e Banco de Dados rodando!"}

# --- NOVAS ROTAS ---

# Rota POST: Para salvar um novo prompt no banco
@app.post("/prompts/", response_model=schemas.PromptResponse)
def criar_prompt(prompt: schemas.PromptCreate, db: Session = Depends(get_db)):
    # Converte os dados do Pydantic para o modelo do SQLAlchemy
    novo_prompt = models.Prompt(**prompt.model_dump())
    db.add(novo_prompt)
    db.commit()
    db.refresh(novo_prompt) # Pega o ID gerado pelo banco
    return novo_prompt

# Rota GET: Para listar todos os prompts salvos
@app.get("/prompts/", response_model=list[schemas.PromptResponse])
def listar_prompts(db: Session = Depends(get_db)):
    prompts = db.query(models.Prompt).all()
    return prompts

# Schema para receber as variáveis que vão preencher o {texto} do prompt
class PromptRunRequest(BaseModel):
    variaveis: dict # Ex: {"texto": "O cliente Carlos comprou um mouse por 50 reais."}

# Rota POST: Para executar o prompt na IA
@app.post("/prompts/{prompt_id}/run")
def rodar_prompt(prompt_id: int, request: PromptRunRequest, db: Session = Depends(get_db)):
    # 1. Busca o prompt salvo no banco de dados
    prompt_salvo = db.query(models.Prompt).filter(models.Prompt.id == prompt_id).first()
    if not prompt_salvo:
        return {"erro": "Prompt não encontrado!"}

    # 2. Substitui a tag {texto} pela variável que o usuário enviou
    try:
        texto_final = prompt_salvo.texto_prompt.format(**request.variaveis)
    except KeyError as e:
        return {"erro": f"Faltou enviar a variável: {e}"}

    # 3. Chama a IA do Google
    start_time = time.time()
    model = genai.GenerativeModel('gemini-2.5-flash')
    resposta = model.generate_content(texto_final)
    end_time = time.time()

    # 4. Devolve o resultado com métricas
    return {
        "prompt_usado": texto_final,
        "resposta_ia": resposta.text,
        "tempo_execucao_segundos": round(end_time - start_time, 2)
    }

app.mount("/app", StaticFiles(directory="frontend", html=True), name="frontend")