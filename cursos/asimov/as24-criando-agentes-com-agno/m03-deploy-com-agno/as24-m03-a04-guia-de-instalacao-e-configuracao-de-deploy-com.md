---
tipo: material
curso: "Engenheiro de Agentes de IA"
disciplina: "Criando Agentes com Agno"
modulo: "Deploy com Agno"
aula: 4
titulo: "Guia de Instalação e Configuração de Deploy com Agno"
duracao: ""
status: material
conteudo_id: 74064
video_id: ""
temas: []
---

# Guia de Instalação e Configuração de Deploy com Agno

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Criando Agentes com Agno](../as24-criando-agentes-com-agno.md) › [Deploy com Agno](as24-m03-deploy-com-agno.md)

← [FastAPI – nossa escolha para deploy](../m03-deploy-com-agno/as24-m03-a03-fastapi-nossa-escolha-para-deploy.md) · [Como funciona uma API com FastAPI?](../m03-deploy-com-agno/as24-m03-a05-como-funciona-uma-api-com-fastapi.md) →

Material: <https://drive.google.com/file/d/18eX-ADCvaBhrZh_xRkYTK7jnFxTXP_6-/view?usp=sharing>

## Conteúdo

Este guia tem como objetivo preparar o ambiente necessário para desenvolver e disponibilizar agentes utilizando o Agno com FastAPI, transformando seu agente em uma solução acessível via navegador, semelhante a um site comum. Ao final, você será capaz de instalar as dependências necessárias, criar um projeto estruturado e executar uma API simples localmente.

Antes de começar, é importante que você já tenha o **Python instalado e funcionando no terminal**. A versão utilizada no curso foi a **3.12**. Também é recomendado criar uma nova pasta, específica para esse módulo do curso, já que todo o ambiente virtual e arquivos de configuração ficarão organizados dentro dela.

#### Preparando o Ambiente

Se você já fez o módulo anterior deste curso, então já tem o **uv** instalado, que é o gerenciador de ambiente e dependências que também será utilizado ao longo desse módulo. O primeiro passo então será abrir o terminal na pasta do projeto e criar o ambiente virtual:

```
# Execute primeiro para criar o ambiente virtual:
uv venv

# Depois, ative o ambiente:
# No Windows:
.venv\Scripts\activate

# Ou no Linux ou Mac:
source .venv/bin/activate
```

```
# Execute primeiro para criar o ambiente virtual:uv venv# Depois, ative o ambiente:# No Windows:.venv\Scripts\activate# Ou no Linux ou Mac:source .venv/bin/activate
```

Se você estiver utilizando os arquivos do curso já prontos, o projeto provavelmente já terá um arquivo `pyproject.toml`. Nesse caso, a forma mais simples de instalar tudo é sincronizando o ambiente com ele através do comando `uv sync`. Esse processo já instala automaticamente todas as bibliotecas necessárias definidas no projeto.

Se você estiver acompanhando o curso desde o início e criando o projeto do zero, o fluxo muda um pouco. Em vez de sincronizar dependências prontas, você irá inicializar o projeto e instalar as bibliotecas manualmente.

Comece inicializando o projeto:

```
uv init
```

```
uv init
```

Isso criará os arquivos essenciais do projeto, como `.gitignore`, `.python-version`, `pyproject.toml` e `readme.md`. Um arquivo `main.py` também pode ser criado, mas ele pode ser removido sem problemas.

Depois disso, com o ambiente virtual já criado e ativado, instale as bibliotecas utilizadas no curso com o comando:

```
uv add fastapi uvicorn sqlalchemy openai pypdf chromadb streamlit watchdog
```

```
uv add fastapi uvicorn sqlalchemy openai pypdf chromadb streamlit watchdog
```

Esse comando instala todas as dependências necessárias de uma vez, evitando erros durante as aulas. Abaixo está um resumo do papel de cada biblioteca no projeto:

| Biblioteca | Função |
|---|---|
| fastapi | Criação de APIs rápidas e modernas |
| uvicorn | Servidor que executa a API |
| sqlalchemy | Manipulação de banco de dados |
| openai | Integração com modelos de IA |
| pypdf | Leitura de arquivos PDF |
| chromadb | Banco vetorial para embeddings |
| streamlit | Criação de interface visual |
| watchdog | Monitoramento de arquivos (reload automático) |

#### Primeiro Teste do Ambiente

Crie um arquivo chamado `exemplo1.py` com o seguinte conteúdo:

```
from fastapi import FastAPI
import uvicorn

app = FastAPI(
    title="FastAPI ASIMOV",
    description="Este é o exemplo 1 da aula 3 da ASIMOV.",
    version="0.1.0",
    contact={
        "name": "Asimov",
        "email": "asimov@example.com",
    },
)

@app.get("/")
def read_root():
    return {"message": "Hello World"}

@app.get("/hello/{name}")
def read_hello_name(name: str):
    return {"message": f"Hello {name}!"}


if __name__ == "__main__":
    uvicorn.run("exemplo1:app", host="0.0.0.0", port=8000, reload=True)
```

```
from fastapi import FastAPIimport uvicornapp = FastAPI(    title="FastAPI ASIMOV",    description="Este é o exemplo 1 da aula 3 da ASIMOV.",    version="0.1.0",    contact={        "name": "Asimov",        "email": "asimov@example.com",    },)@app.get("/")def read_root():    return {"message": "Hello World"}@app.get("/hello/{name}")def read_hello_name(name: str):    return {"message": f"Hello {name}!"}if __name__ == "__main__":    uvicorn.run("exemplo1:app", host="0.0.0.0", port=8000, reload=True)
```

A forma correta de executar os scripts ao longo do curso é utilizando o comando `uv run`, pois ele garante que o ambiente virtual correto está sendo utilizado. Para rodar o exemplo acima:

```
uv run exemplo1.py
```

```
uv run exemplo1.py
```

Evite usar apenas `python arquivo.py`, pois isso pode executar o código fora do ambiente virtual e gerar erros.

Após executar o comando, o servidor será iniciado localmente e você poderá acessar a documentação automática da API no navegador pelo link: [http://localhost:8000/docs](http://localhost:8000/docs).

Nessa interface, você pode visualizar todos os endpoints disponíveis, testar requisições diretamente pelo navegador e ver as respostas da API em tempo real.

O próximo exemplo (exemplo2.py) segue exatamente o mesmo fluxo: criar o arquivo com o código → executar com `uv run` → acessar o resultado pelo navegador.

#### Deploy

> Essa seção corresponde à aula **3.5. Criando endpoints para agentes com FastAPI**, onde entramos de fato na etapa de deploy do projeto.

Para organizar melhor os arquivos, crie uma nova pasta dentro do projeto para armazenar os códigos desenvolvidos nesta seção. Essa pasta será usada para separar os exemplos de deploy dos exemplos feitos anteriormente.

Utilizaremos serviços externos, então é necessário configurar suas chaves de API. Crie um arquivo chamado `.env` dentro desta pasta e adicione sua API key da seguinte maneira: `OPENAI_API_KEY=sua_chave_openai`.

Nesta etapa, será utilizado um código desenvolvido no módulo anterior pelo professor Rodrigo; porém, como o Agno passou por atualizações, será necessário fazer alguns ajustes para que o código funcione corretamente na versão atual. Ao final das modificações, o arquivo `exemplo1.py`, dentro da pasta `deploy`, deverá ter a seguinte estrutura:

```
from agno.agent import Agent
from agno.db.sqlite import SqliteDb
from agno.models.openai import OpenAIChat
from agno.knowledge.reader.pdf_reader import PDFReader
from agno.knowledge.knowledge import Knowledge
from agno.vectordb.chroma import ChromaDb
from fastapi import FastAPI
import uvicorn
import asyncio
import os
from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv())

vector_db = ChromaDb(collection="pdf_agent", path="tmp/chromadb", persistent_client=True)

knowledge = Knowledge(vector_db=vector_db)
db = SqliteDb(session_table="agent_session", db_file="tmp/agent.db")

agent = Agent(
    name= "Agente de PDF",
    model= OpenAIChat(id="gpt-5-nano", api_key=os.getenv("OPENAI_API_KEY")),
    db= db,
    knowledge=knowledge,
    add_history_to_context= True,
    search_knowledge=True,
    debug_mode=True,
)

app = FastAPI(title="Agente de PDF", description="API para responder perguntas sobre o PDF")

@app.post("/agente_pdf")
def agente_pdf(pergunta: str):
    response = agent.run(pergunta)
    messages = response.messages[-1]
    return {"message": agent.run(pergunta)}

  
if __name__ == "__main__":
    asyncio.run(knowledge.add_content_async(
        url="https://s3.sa-east-1.amazonaws.com/static.grendene.aatb.com.br/releases/2417_2T25.pdf",
        metadata={"source":"Grendene", "type":"pdf", "description":"Relatório Trimestral 2T25"},
        skip_if_exists=True,
        reader=PDFReader()
    ))

    uvicorn.run("exemplo1:app", host="0.0.0.0", port=8000, reload=True)
```

```
from agno.agent import Agentfrom agno.db.sqlite import SqliteDbfrom agno.models.openai import OpenAIChatfrom agno.knowledge.reader.pdf_reader import PDFReaderfrom agno.knowledge.knowledge import Knowledgefrom agno.vectordb.chroma import ChromaDbfrom fastapi import FastAPIimport uvicornimport asyncioimport osfrom dotenv import load_dotenv, find_dotenvload_dotenv(find_dotenv())vector_db = ChromaDb(collection="pdf_agent", path="tmp/chromadb", persistent_client=True)knowledge = Knowledge(vector_db=vector_db)db = SqliteDb(session_table="agent_session", db_file="tmp/agent.db")agent = Agent(    name= "Agente de PDF",    model= OpenAIChat(id="gpt-5-nano", api_key=os.getenv("OPENAI_API_KEY")),    db= db,    knowledge=knowledge,    add_history_to_context= True,    search_knowledge=True,    debug_mode=True,)app = FastAPI(title="Agente de PDF", description="API para responder perguntas sobre o PDF")@app.post("/agente_pdf")def agente_pdf(pergunta: str):    response = agent.run(pergunta)    messages = response.messages[-1]    return {"message": agent.run(pergunta)}  if __name__ == "__main__":    asyncio.run(knowledge.add_content_async(        url="https://s3.sa-east-1.amazonaws.com/static.grendene.aatb.com.br/releases/2417_2T25.pdf",        metadata={"source":"Grendene", "type":"pdf", "description":"Relatório Trimestral 2T25"},        skip_if_exists=True,        reader=PDFReader()    ))    uvicorn.run("exemplo1:app", host="0.0.0.0", port=8000, reload=True)
```

Com esse código, execute no terminal:

```
uv run deploy/exemplo1.py
```

```
uv run deploy/exemplo1.py
```

E acesse a documentação novamente pelo link: [http://localhost:8000/docs](http://localhost:8000/docs).

##### AgentOS e AgentUI

> Essa seção corresponde às aulas **3.6. Agno AgentOS – uma alternativa simplificada** e **3.7. Frontend para sua API com AgentUI**.

Nessa etapa, após construirmos o `exemplo2.py`, também é possível acessar a documentação da API, assim como fizemos anteriormente, porém agora através do link: [http://localhost:7777/docs](http://localhost:7777/docs). Isso acontece porque o AgentOS já sobe automaticamente uma API baseada em FastAPI, com diversos endpoints prontos para uso.

No entanto, o objetivo aqui vai além de apenas visualizar a documentação. Precisamos agora criar uma interface visual para que usuários consigam interagir com o agente de forma simples, sem precisar acessar endpoints diretamente ou utilizar ferramentas técnicas. Para isso, utilizaremos o **AgentUI**, uma interface pronta que se conecta à nossa API e permite testar o agente como se fosse um chat.

No guia e nas aulas do módulo anterior já ensinamos como configurar o AgentOS e o AgentUI. Caso você ainda não os tenha configurado, ou esteja com alguma dúvida nesse processo, é importante retornar ao conteúdo anterior e garantir que tudo esteja funcionando corretamente antes de prosseguir.

Com tudo configurado, o próximo passo é iniciar o backend (AgentOS) executando o arquivo:

```
uv run deploy/exemplo2.py
```

```
uv run deploy/exemplo2.py
```

Em seguida, no CMD (Windows) ou no terminal (Linux/macOS), inicie o frontend (AgentUI):

```
cd agent-ui
npm run dev
```

```
cd agent-uinpm run dev
```

Após executar, acesse o endereço indicado no terminal (geralmente [http://localhost:3000](http://localhost:3000/)).

**Importante:**
Para que a interface funcione corretamente, é necessário que o AgentOS esteja rodando na porta `7777` e que o AgentUI esteja rodando na porta `3000`. Com ambos ativos, você conseguirá interagir com seu agente através de uma interface visual completa.

##### Streamlit

> Essa seção corresponde à aula **3.8. Frontend para sua API com Streamlit**.

Diferente do AgentUI, que já fornece uma interface pronta, aqui teremos mais controle sobre o funcionamento da aplicação, pois seremos responsáveis por fazer as requisições para a API e exibir as respostas manualmente.

Antes de iniciar, certifique-se de que o AgentOS (backend) está rodando:

```
uv run deploy/exemplo2.py
```

```
uv run deploy/exemplo2.py
```

Com a API ativa, execute o arquivo do Streamlit (conforme criado na aula):

```
streamlit run deploy/exemplo4.py
```

```
streamlit run deploy/exemplo4.py
```

Após executar o comando, o Streamlit irá disponibilizar um endereço no terminal (geralmente [http://localhost:8501](http://localhost:8501/)). Acesse esse link no navegador para visualizar a interface.

**Importante:** O AgentOS deve estar rodando (porta `7777`) e o Streamlit deve estar rodando em outra porta (geralmente `8501`). Com isso, você terá uma interface personalizada que se comunica diretamente com sua API, permitindo maior flexibilidade para adaptar a aplicação às suas necessidades.

#### Conclusão

Neste guia, você configurou todo o ambiente necessário para desenvolver e testar seu agente com Agno. Passou pela criação do projeto com `uv`, instalação das dependências, execução correta dos scripts, construção de uma API com FastAPI e uso do AgentOS para facilitar a criação de endpoints. Também viu como integrar interfaces visuais com AgentUI e Streamlit, permitindo que o agente seja utilizado de forma mais acessível. Com isso, seu ambiente está pronto para evoluir o projeto e seguir para a etapa de deploy, onde sua aplicação poderá ser disponibilizada para outras pessoas pela internet.

---

← [FastAPI – nossa escolha para deploy](../m03-deploy-com-agno/as24-m03-a03-fastapi-nossa-escolha-para-deploy.md) · [Como funciona uma API com FastAPI?](../m03-deploy-com-agno/as24-m03-a05-como-funciona-uma-api-com-fastapi.md) →
