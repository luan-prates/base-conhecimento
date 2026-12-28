---
tipo: material
curso: "Engenheiro de Agentes de IA"
disciplina: "Criando Agentes com Agno"
modulo: "Criando Agentes com Agno"
aula: 11
titulo: "Quiz 2 – Criando Agentes com Agno"
duracao: ""
status: material
conteudo_id: 80171
video_id: ""
temas: []
---

# Quiz 2 – Criando Agentes com Agno

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Criando Agentes com Agno](../as24-criando-agentes-com-agno.md) › [Criando Agentes com Agno](as24-m02-criando-agentes-com-agno.md)

← [Sistemas multi-agentes](../m02-criando-agentes-com-agno/as24-m02-a10-sistemas-multi-agentes.md) · [O que é o deploy?](../m03-deploy-com-agno/as24-m03-a01-o-que-e-o-deploy.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. No processo de RAG (Geração Aumentada por Recuperação), como se chama a etapa de quebrar um documento grande em pedaços menores para processamento?**

- Vectorizing
- Embedding
- Prompting
- Chunking

**2. No contexto do Agno, qual é a principal diferença entre o histórico de conversas e a funcionalidade de “Memória”?**

- O histórico é obrigatório para todos os agentes, enquanto a Memória só funciona em modelos gratuitos.
- A Memória é salva apenas em arquivos PDF e o histórico em bancos SQL.
- Não existe diferença técnica; são apenas termos diferentes para o mesmo recurso.
- O histórico salva o log das mensagens, enquanto a Memória foca em salvar preferências e características do usuário.

**3. Ao criar uma ferramenta própria (Custom Tool), por que a documentação (docstring) da função é considerada fundamental no Agno?**

- Para que o agente saiba em qual cor a resposta deve aparecer no terminal.
- Apenas para que outros desenvolvedores humanos entendam o propósito do código.
- Porque o Python não permite a execução de funções sem comentários internos.
- Porque o Agno utiliza essa descrição para explicar ao modelo de linguagem o que a ferramenta faz e como usá-la.

**4. O que acontece com o histórico de conversas (sessions) de um agente se um sistema de “Storage” não for configurado?**

- As sessões são voláteis (stateless) e os dados são perdidos assim que a execução termina.
- As conversas são salvas permanentemente na nuvem pública do Agno.
- O agente armazena os dados na memória RAM do computador para sempre.
- O histórico é armazenado automaticamente no arquivo de código .py.

**5. Qual gerenciador de pacotes para Python o Agno recomenda utilizar por ser significativamente mais rápido que o Pip ou o Poetry?**

- Conda
- Pyenv
- Uv
- Npm

**6. Para que serve um banco de dados vetorial (como o ChromaDB) em um agente que utiliza conhecimento externo (Knowledge)?**

- Para armazenar vetores e permitir a busca de informações por similaridade semântica nos documentos.
- Para converter automaticamente textos em tabelas complexas do Excel.
- Para armazenar as senhas e logins de acesso do desenvolvedor.
- Para hospedar o site do agente na internet de forma gratuita.

**7. Qual é a função principal do AgentOS dentro do ecossistema do Agno?**

- Aumentar a velocidade da conexão de internet para o modelo responder mais rápido.
- Criar um servidor (baseado em FastAPI) que serve como ponte entre o agente e interfaces visuais como o AgentUI.
- Substituir o sistema operacional do computador (como Windows ou Linux).
- Traduzir o código Python do agente para outras linguagens de programação.

**8. Para que serve o arquivo .env no desenvolvimento de agentes com o framework Agno?**

- Para instalar automaticamente as bibliotecas necessárias do sistema.
- Para escrever o código principal do agente em Python.
- Para armazenar chaves de acesso (API Keys) e variáveis de ambiente de forma segura.
- Para criar a interface visual do chat para o usuário final.

**9. Qual é a classe base do framework Agno utilizada para construir a maioria dos projetos de agentes e que abstrai a lógica de prompts e funções?**

- Tool
- Model
- Team
- Agent

**10. O que define a arquitetura de um “Team” (Time) no Agno?**

- Um modelo de linguagem que responde em vários idiomas ao mesmo tempo sem ajuda externa.
- Uma função que divide o custo da API entre diferentes usuários do sistema.
- Um agente orquestrador que utiliza outros agentes especializados como se fossem ferramentas para resolver tarefas complexas.
- Um grupo de programadores que trabalha simultaneamente no mesmo arquivo de código.

---

← [Sistemas multi-agentes](../m02-criando-agentes-com-agno/as24-m02-a10-sistemas-multi-agentes.md) · [O que é o deploy?](../m03-deploy-com-agno/as24-m03-a01-o-que-e-o-deploy.md) →
