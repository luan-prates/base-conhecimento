---
tipo: material
curso: "Engenheiro de Agentes de IA"
disciplina: "Criando Agentes com Agno"
modulo: "Deploy com Agno"
aula: 10
titulo: "GitHub e Deploy no Render"
duracao: ""
status: material
conteudo_id: 74065
video_id: ""
temas: []
---

# GitHub e Deploy no Render

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Criando Agentes com Agno](../as24-criando-agentes-com-agno.md) › [Deploy com Agno](as24-m03-deploy-com-agno.md)

← [Frontend para sua API com Streamlit](../m03-deploy-com-agno/as24-m03-a09-frontend-para-sua-api-com-streamlit.md) · [Deploy do projeto no Render](../m03-deploy-com-agno/as24-m03-a11-deploy-do-projeto-no-render.md) →

Material: <https://drive.google.com/file/d/18eX-ADCvaBhrZh_xRkYTK7jnFxTXP_6-/view?usp=sharing>

## Conteúdo

Atenção: antes de prosseguir com as aulas e fazer o deploy no Render, é necessário fazer o upload do projeto no GitHub. Isso é importante porque o Render irá acessar os arquivos diretamente do seu repositório para conseguir instalar as dependências e executar a aplicação.

Neste projeto, os principais arquivos utilizados no deploy são o `exemplo2.py` (backend do agente), o `exemplo4.py` (frontend desenvolvido com Streamlit) e o arquivo `pyproject.toml`, pois ele informa ao Render a versão do Python e as bibliotecas necessárias para executar o projeto.

**Importante:** **Nunca envie o arquivo `.env` para o GitHub. Suas chaves de API devem ser configuradas diretamente no painel do Render, na seção Environment Variables.**

#### Passo a Passo para Subir o Projeto no GitHub

Primeiro, crie um novo repositório no GitHub. Para isso, acesse o GitHub, clique em **New Repository**, escolha um nome para o projeto, como `meu-projeto-agno`, e finalize clicando em **Create Repository**.

Depois, abra o terminal dentro da pasta do seu projeto e inicialize o Git na pasta:

```
git init
```

```
git init
```

Em seguida, adicione os arquivos do projeto:

```
git add .
```

```
git add .
```

Agora, crie um commit com uma descrição simples:

```
git commit -m "primeiro commit"
```

```
git commit -m "primeiro commit"
```

O commit funciona como um “salvamento” do estado atual do projeto, acompanhado de uma descrição.

Depois, conecte sua pasta local ao repositório criado no GitHub:

```
# Substitua `LINK_DO_SEU_REPOSITORIO` pelo link gerado pelo GitHub. Esse link geralmente termina com .git:
git remote add origin [LINK_DO_SEU_REPOSITORIO]
```

```
# Substitua `LINK_DO_SEU_REPOSITORIO` pelo link gerado pelo GitHub. Esse link geralmente termina com .git:git remote add origin [LINK_DO_SEU_REPOSITORIO]
```

Por fim, envie os arquivos para o GitHub:

```
git branch -M main
git push -u origin main
```

```
git branch -M maingit push -u origin main
```

Com os arquivos no GitHub, o projeto estará pronto para ser conectado ao Render e seguir para a etapa de deploy.

#### Deploy no Render

> Essa seção corresponde à aula **3.9. Deploy no Render**, recomendamos ler esta seção antes de assistir ao próximo vídeo, para que o passo a passo e a explicação do professor fiquem mais claros.

Nesta etapa final, vamos disponibilizar nossa aplicação na internet utilizando o **Render**, permitindo que outras pessoas acessem tanto a API quanto a interface do agente através de um link público.

O deploy será feito em duas partes, a primeira sendo o **Backend (API com AgentOS/FastAPI)** e a segunda o **Frontend (interface com Streamlit)**.

Para criar o serviço no Render, acesse o site: [https://render.com](https://render.com/), faça login e, no painel inicial, clique em **New → Web Service**. Em seguida conecte sua conta do GitHub, selecione o repositório do projeto que você criou e defina um nome para o serviço.

##### Parte 1 – Configurando o Backend (API)

Preencha os campos principais:

- **Start Command:** `uv run deploy/exemplo2.py`
- **Environment Variables:** adicione os dados a seguir

```
OPENAI_API_KEY sua_chave_aqui
PORT 10000
```

```
OPENAI_API_KEY sua_chave_aquiPORT 10000
```

No código `exemplo2.py`, garanta que o servidor esteja configurado assim:

```
agent_os.serve(app="exemplo2:app", host="0.0.0.0", port=10000, reload=True)
```

Se fizer essa alteração, faça um novo commit para atualizar a branch no GitHub. Isso é necessário para que o Render consiga expor corretamente a aplicação.

Após isso, clique em **Deploy Web Service**. Quando o deploy terminar, você receberá um link público, como:

https://seu-projeto.onrender.com

E você pode testar a API acessando:

https://seu-projeto.onrender.com/docs

##### Parte 2 – Configurando o Frontend (Streamlit)

Agora, crie um novo Web Service para o frontend e preencha:

- **Start Command:** `streamlit run deploy/exemplo4.py`
- **Environment Variables:** adicione os dados a seguir

```
PORT=8501
```

```
PORT=8501
```

No código `exemplo4.py`, garanta que a seguinte linha do código esteja configurada assim:

```
# O que antes era:
ENDPOINT = f"http://localhost:7777/agents/{AGENT_ID}/runs"

# Agora deve ser o seu link do Render, assim:
ENDPOINT = f"https://seu-projeto.onrender.com/agents/{AGENT_ID}/runs"
```

```
# O que antes era:ENDPOINT = f"http://localhost:7777/agents/{AGENT_ID}/runs"# Agora deve ser o seu link do Render, assim:ENDPOINT = f"https://seu-projeto.onrender.com/agents/{AGENT_ID}/runs"
```

Se fizer essa alteração, faça um novo commit para atualizar a branch no GitHub. Isso é necessário para que o Render consiga expor corretamente a aplicação.

Após isso, clique em **Deploy Web Service**. Após o deploy do frontend, o Render fornecerá um novo link que, ao ser acessado, você verá a interface do agente rodando diretamente no navegador, sem necessidade de instalar nada.

Com isso, sua aplicação está oficialmente publicada e acessível via internet, completando todo o ciclo desde o desenvolvimento local até o deploy em produção!

---

← [Frontend para sua API com Streamlit](../m03-deploy-com-agno/as24-m03-a09-frontend-para-sua-api-com-streamlit.md) · [Deploy do projeto no Render](../m03-deploy-com-agno/as24-m03-a11-deploy-do-projeto-no-render.md) →
