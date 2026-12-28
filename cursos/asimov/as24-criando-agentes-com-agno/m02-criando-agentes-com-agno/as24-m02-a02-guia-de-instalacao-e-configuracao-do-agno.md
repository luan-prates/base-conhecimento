---
tipo: material
curso: "Engenheiro de Agentes de IA"
disciplina: "Criando Agentes com Agno"
modulo: "Criando Agentes com Agno"
aula: 2
titulo: "Guia de Instalação e Configuração do Agno"
duracao: ""
status: material
conteudo_id: 72329
video_id: ""
temas: []
---

# Guia de Instalação e Configuração do Agno

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Criando Agentes com Agno](../as24-criando-agentes-com-agno.md) › [Criando Agentes com Agno](as24-m02-criando-agentes-com-agno.md)

← [Configurando o Agno](../m02-criando-agentes-com-agno/as24-m02-a01-configurando-o-agno.md) · [Criando nosso primeiro Agente](../m02-criando-agentes-com-agno/as24-m02-a03-criando-nosso-primeiro-agente.md) →

Material: <https://drive.google.com/file/d/18eX-ADCvaBhrZh_xRkYTK7jnFxTXP_6-/view?usp=sharing>

## Conteúdo

Este guia tem como objetivo deixar o seu ambiente completamente preparado antes de iniciar as aulas, reduzindo ao máximo possíveis erros técnicos durante o curso. Ao final, você será capaz de instalar as dependências necessárias, configurar corretamente o ambiente e executar seu primeiro agente.

Antes de começar, é importante que você já tenha o **Python instalado e funcionando no terminal**. A versão utilizada no curso foi a **3.12**. Também é recomendado criar uma pasta específica para o projeto do curso, já que todo o ambiente virtual e arquivos de configuração ficarão organizados dentro dela.

#### Instalando o uv e Preparando o Ambiente

O primeiro passo é instalar o **uv**, que será o gerenciador de ambiente e dependências utilizado ao longo de todo o curso.

Abra o terminal na pasta do projeto e execute:

```
pip install uv
```

```
pip install uv
```

Se você estiver utilizando os arquivos do curso já prontos, o projeto provavelmente já terá um arquivo `pyproject.toml`. Nesse caso, a forma mais simples de instalar tudo é sincronizando o ambiente com ele.

Primeiro, crie o ambiente virtual:

```
# Execute primeiro para criar o ambiente virtual:
uv venv

# Depois, ative o ambiente:
# No Windows:
.venv\Scripts\activate

# Ou no Linux ou Mac:
source .venv/bin/activate

# Com o ambiente ativo, basta sincronizar as dependências:
uv sync
```

```
# Execute primeiro para criar o ambiente virtual:uv venv# Depois, ative o ambiente:# No Windows:.venv\Scripts\activate# Ou no Linux ou Mac:source .venv/bin/activate# Com o ambiente ativo, basta sincronizar as dependências:uv sync
```

Esse processo já instala automaticamente todas as bibliotecas necessárias definidas no projeto.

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
uv add agno==2 python-dotenv groq openai fastapi uvicorn sqlalchemy chromadb pypdf chonkie ddgs tavily-python yfinance
```

```
uv add agno==2 python-dotenv groq openai fastapi uvicorn sqlalchemy chromadb pypdf chonkie ddgs tavily-python yfinance
```

Esse comando instala todas as dependências necessárias de uma vez, evitando erros ao longo das aulas. Abaixo está um resumo do papel de cada biblioteca no projeto:

| Biblioteca | Descrição |
|---|---|
| Agno | Framework principal do curso, responsável por criar e gerenciar agentes, ferramentas, memória, RAG e integração com modelos de linguagem. |
| python-dotenv | Permite carregar variáveis de ambiente a partir do arquivo .env, como chaves de API de forma segura. |
| groq | SDK para acessar modelos de linguagem hospedados na Groq (como LLaMA), utilizado no início do curso por ser gratuito e rápido. |
| openai | SDK da OpenAI, utilizado para acessar modelos GPT e gerar embeddings, especialmente em tarefas mais avançadas e RAG. |
| tavily-python | SDK da Tavily, utilizado para permitir que agentes façam buscas na internet em tempo real. |
| fastapi | Framework para criação de APIs em Python, usado para expor agentes e aplicações localmente. |
| uvicorn | Servidor ASGI utilizado para rodar aplicações FastAPI localmente. |
| sqlalchemy | Biblioteca para trabalhar com bancos de dados SQL, usada para persistência de sessões e memória com SQLite. |
| chromadb | Banco de dados vetorial utilizado em projetos de RAG para armazenar embeddings e realizar buscas semânticas. |
| pypdf | Biblioteca para leitura e extração de texto de arquivos PDF, utilizada na construção de bases de conhecimento. |
| chonkie | Biblioteca auxiliar para processamento e divisão de texto em partes (chunking), útil em pipelines de RAG. |
| ddgs | Biblioteca para buscas na web via DuckDuckGo, usada como alternativa ou complemento a outras ferramentas de busca. |
| yfinance | Biblioteca para obter dados do mercado financeiro (cotações, histórico de preços e informações de empresas), usada pelo agente analista com o `YFinanceTools` do Agno. |

#### Configuração do arquivo `.env` e chaves de API

O curso utiliza serviços externos, então é necessário configurar suas chaves de API logo no início. Crie um arquivo chamado `.env` na raiz do projeto e adicione:

```
GROQ_API_KEY=sua_chave_groq
OPENAI_API_KEY=sua_chave_openai
TAVILY_API_KEY=sua_chave_tavily
```

```
GROQ_API_KEY=sua_chave_groqOPENAI_API_KEY=sua_chave_openaiTAVILY_API_KEY=sua_chave_tavily
```

Nos códigos, essas variáveis são carregadas com:

```
from dotenv import load_dotenv
load_dotenv()
```

```
from dotenv import load_dotenvload_dotenv()
```

Você pode obter essas chaves pesquisando por:

- Groq API Key;
- OpenAI API Key;
- Tavily API Key.

Groq e Tavily possuem planos gratuitos. Já a OpenAI exige a adição de créditos, mas valores baixos já são suficientes para acompanhar o curso.

#### Criando o Primeiro Script

Para validar se tudo está funcionando corretamente, vamos criar um primeiro script simples que faz uma chamada a um modelo de linguagem.

Crie um arquivo chamado `0_llm_call.py` e adicione:

```
from agno.models.groq import Groq
from agno.models.message import Message

# ===================
# Carregando as APIs
# ===================
from dotenv import load_dotenv
load_dotenv()

# ===================================
# Selecionando o Modelo de Linguagem
# ===================================
model = Groq(id="qwen/qwen3.8-27b")
 
# ================================
# Inserindo a mensagem do usuário
# ================================
user_message = Message(role="user", content="Olá, meu nome é Fulano da Silva.")

# =======================
# Mensagem do Assistente
# =======================
assistant_message = Message(role="assistant", content="")

  
# ==========
# Invocar
# ==========
response = model.invoke(
    messages=[user_message],
    assistant_message=assistant_message)
print(response.content)
```

```
from agno.models.groq import Groqfrom agno.models.message import Message# ===================# Carregando as APIs# ===================from dotenv import load_dotenvload_dotenv()# ===================================# Selecionando o Modelo de Linguagem# ===================================model = Groq(id="qwen/qwen3.8-27b") # ================================# Inserindo a mensagem do usuário# ================================user_message = Message(role="user", content="Olá, meu nome é Fulano da Silva.")# =======================# Mensagem do Assistente# =======================assistant_message = Message(role="assistant", content="")  # ==========# Invocar# ==========response = model.invoke(    messages=[user_message],    assistant_message=assistant_message)print(response.content)
```

Esse script faz uma chamada simples ao modelo da Groq e retorna uma resposta baseada na mensagem enviada.

#### Como Executar os Arquivos do Curso

A forma correta de executar os scripts ao longo do curso é utilizando o comando `uv run`, pois ele garante que o ambiente virtual correto está sendo utilizado. Para rodar o exemplo acima:

```
uv run 0.llm_call.py
```

```
uv run 0.llm_call.py
```

Evite usar apenas `python arquivo.py`, pois isso pode executar o código fora do ambiente virtual e gerar erros difíceis de identificar.

#### Node.js, AgentOS e Agent UI

> Atenção: essa seção é recomendada a partir da aula **AgentOS e AgentUI: instalação e integração**.

Em alguns momentos do curso, além de rodar os agentes diretamente pelo terminal, você também irá utilizar uma **interface visual** para interagir com eles. Essa interface facilita bastante o desenvolvimento, pois permite visualizar respostas, histórico e comportamento dos agentes de forma mais organizada.

Para isso, será necessário instalar o Node.js: [https://nodejs.org/en/download](https://nodejs.org/en/download).

Ele é um ambiente de execução para JavaScript fora do navegador e, neste contexto, ele será utilizado apenas para rodar a interface gráfica dos agentes (Agent UI). Você não precisa saber JavaScript para utilizá-lo; ele será usado apenas como suporte para a interface.

Após a instalação, abra o terminal (Windows PowerShell ou terminal do Linux/Mac) e verifique se tudo está funcionando corretamente: 

```
node --version
```

```
node --version
```

Se aparecer a versão instalada, está tudo certo.

O **Agent UI** é a interface visual que permite conversar com seus agentes de forma mais amigável, sem precisar usar o terminal. Ele se conecta ao **AgentOS** e oferece uma experiência semelhante a um chat, facilitando testes, debug e exploração do comportamento dos agentes.

Primeiro, para clonar o Agent UI, ainda no terminal insira o comando:

```
npx create-agent-ui@latest
```

```
npx create-agent-ui@latest
```

Quando solicitado, digite `y` para criar um novo projeto e instalar as dependências. Após isso, você precisará acessar a pasta onde está o projeto do Agent UI. No terminal coloque:

```
cd agent-ui
```

```
cd agent-ui
```

Dentro dessa pasta, execute os comandos:

```
npm install
npm run dev
```

```
npm installnpm run dev
```

O primeiro comando instala as dependências do projeto. O segundo inicia a interface. Após isso, abra o navegador no endereço: `http://localhost:3000`. É importante manter o terminal aberto enquanto estiver utilizando a interface, pois é ele que mantém o serviço em execução.

Agora, com o Agent UI aberto, você deve conectar ao seu AgentOS. Normalmente, isso é feito selecionando o endpoint local, como: `http://localhost:7777`. Se tudo estiver configurado corretamente, seus agentes aparecerão automaticamente na interface e você já poderá interagir com eles de forma visual.

O uso do Agent UI é opcional, mas altamente recomendado. Ele torna o processo de desenvolvimento muito mais visual e intuitivo, principalmente quando você começa a trabalhar com múltiplos agentes, memória e ferramentas.

#### Conclusão e Próximos Passos

Ao concluir esta etapa, seu ambiente já está completamente preparado para acompanhar o curso sem interrupções técnicas. Você configurou o `uv`, criou e ativou um ambiente virtual, instalou todas as dependências necessárias e validou o funcionamento com seu primeiro script utilizando um modelo de linguagem.

Além disso, você também preparou a integração com APIs externas através do arquivo `.env` e conheceu o fluxo correto de execução dos arquivos com `uv run`, que será utilizado ao longo de todo o curso.

De forma opcional, você também configurou o Node.js e o Agent UI, que irão facilitar bastante a visualização e o desenvolvimento dos agentes nas próximas aulas.

Com tudo isso pronto, você já tem a base técnica necessária para focar no mais importante: entender como construir, evoluir e aplicar agentes na prática.

---

← [Configurando o Agno](../m02-criando-agentes-com-agno/as24-m02-a01-configurando-o-agno.md) · [Criando nosso primeiro Agente](../m02-criando-agentes-com-agno/as24-m02-a03-criando-nosso-primeiro-agente.md) →
