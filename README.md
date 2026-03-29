# 🧠 Prompt Registry Dashboard

Um ecossistema Full-Stack desenvolvido para solucionar um dos maiores desafios das operações de Inteligência Artificial (LLM Ops): o versionamento, teste e gerenciamento de prompts.

Este projeto fornece uma interface unificada onde é possível salvar diferentes versões de instruções, executar testes dinâmicos usando a API do Google Gemini e analisar métricas de tempo de resposta, facilitando o fluxo de engenharia de prompts.

## 🚀 Arquitetura e Tecnologias

O projeto foi construído focado em performance e simplicidade, unindo um backend robusto com uma interface fluida:

* **Frontend:** HTML5, Vanilla JavaScript (Fetch API) e Tailwind CSS para um design responsivo e moderno.
* **Backend:** Python 3 com FastAPI (alta performance e documentação automática via Swagger).
* **Banco de Dados:** SQLite e SQLAlchemy (ORM) para persistência segura das versões dos prompts.
* **Integração IA:** SDK Oficial do `google-generativeai` (Modelo Gemini Flash).
* **Arquitetura:** O Frontend é servido estaticamente pelo próprio FastAPI via `StaticFiles`, eliminando gargalos de CORS e simplificando o deploy.

## ✨ Funcionalidades Principais

* **CRUD de Prompts:** Registro de instruções no banco de dados com nome, versão e modelo alvo.
* **Variáveis Dinâmicas:** Suporte a tags (ex: `{texto}`) dentro dos prompts, preenchidas em tempo de execução via interface.
* **Teste em Tempo Real:** Conexão direta com a IA do Google para processar a requisição e devolver o resultado formatado.
* **Métricas de Execução:** Cálculo preciso do tempo que a IA levou para responder, essencial para otimização de custos em LLM Ops.

## 🛠️ Como rodar o projeto localmente

Siga os passos abaixo para testar a aplicação na sua máquina:

**1. Clone o repositório e acesse a pasta:**
```bash
git clone [https://github.com/Breno-Crespo/Prompt_Registry_Dashboard](https://github.com/Breno-Crespo/Prompt_Registry_Dashboard)
cd prompt-registry-dashboard


2. Crie e ative o ambiente virtual:

Bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate
3. Instale as dependências:

Bash
pip install fastapi uvicorn sqlalchemy google-generativeai python-dotenv aiofiles
4. Configure as variáveis de ambiente:
Crie um arquivo .env na raiz do projeto e insira a sua chave do Google AI Studio:

Snippet de código
GEMINI_API_KEY=sua_chave_secreta_aqui
5. Inicie o servidor:

Bash
uvicorn main:app --reload
6. Acesse a aplicação:
Abra o seu navegador e acesse: http://127.0.0.1:8000/app
(A documentação da API via Swagger estará disponível em http://127.0.0.1:8000/docs)

👨‍💻 Autor
Criado por Breno para estudos e demonstração de habilidades práticas em Engenharia de Software e IA.