---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Inteligência Artificial"
modulo: "Model Context Protocol"
aula: 6
titulo: "Recomendações de MCPs"
duracao: "09:13"
status: transcrita
conteudo_id: 1350
video_id: "c6eeea63-2a1f-459f-9ae8-d8b0cf0ae4ea"
temas: []
---

# Recomendações de MCPs

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Inteligência Artificial](../dp20-inteligencia-artificial.md) › [Model Context Protocol](dp20-m04-model-context-protocol.md)

← [Repositórios MCP](../m04-model-context-protocol/dp20-m04-a05-repositorios-mcp.md) · [Usando MCP na Prática](../m04-model-context-protocol/dp20-m04-a07-usando-mcp-na-pratica.md) →

## Transcrição

**[00:00]** Agora, ô Fabrício, você, cara, tá usando IA aí no seu dia a dia, você criou esse módulo aqui de IA na formação, cara, não tem nenhum MCP que você recomenda aí, você não recomenda aí o uso de alguns MCPs? E aí, é claro, que eu separei alguns MCPs aqui que eu recomendo que você comece a estudar, que você comece a utilizar no seu fluxo com IA, certo? O primeiro que eu quero mostrar pra você aqui é o MCP do próprio GitHub. Esse MCP Server, ele vai conectar a sua inteligência artificial direto com o GitHub.

**[00:45]** e aí o que você pode fazer com esse mcp server você consegue aqui ó navegar pelos seus repositórios e também fazer busca de código certo você consegue fazer gerenciamento de repositório você consegue abrir issues, você consegue automatizar processos de PR, você inclusive consegue fazer review de código, você consegue fazer code review utilizando SMCP, você consegue gerenciar os seus workflows utilizando GitHub Actions. Certo? Você consegue conectar com o seu GitHub Actions para saber a execução de workflows, você conseguir fazer análise de falhas e por aí vai. Análise de código, você consegue acessar discussões, gerenciar notificações e por aí vai. São alguns exemplos de casos de uso, mas basicamente você vai ter aqui conexão direta da IA com a sua conta do GitHub e acesso ao GitHub.

**[01:50]** A configuração é claro que você vai precisar fazer. utilizando aqui a autenticação, utilizando aqui a chave de acesso ao GitHub, para que o GitHub saiba que você é você. Então, o link desse aqui, de outras recomendações que eu vou fazer, vai estar disponível para você aí embaixo na plataforma. Então, acessa, dá uma olhada e começa a utilizar, beleza? Outro aqui que eu recomendo é o Context 7. O que é esse Context 7? Quando nós trabalhamos com inteligência artificial, nós vimos que vamos utilizar os LLMs, que vão ser o Large Language Models. Eles vão ser alimentados por uma base de conhecimento, uma base de dados, que vão ser os parâmetros armazenados naquele LLM.

**[02:46]** Mas esses dados, eles nunca estão atualizados. Eu nunca vou ter um LRM que vai estar atualizado com a base de dados atual, com o conhecimento, entre aspas, atualizado ali do mundo, vamos dizer assim. E quando a gente fala em programação, quando a gente fala em desenvolvimento, as coisas mudam muito rápido, não é verdade? Sempre sai uma versão nova de biblioteca, um novo recurso, uma nova versão de uma linguagem e por aí vai. Mas como é que eu faço para que a IA consiga trabalhar com essa versão atualizada da linguagem, da biblioteca, seja lá o que for, se o meu modelo nunca vai estar atualizado?

**[03:36]** O que normalmente a gente faz? Nós utilizamos documentação. Nós consultamos a documentação. Então, o Context Server, ele é justamente um MCP que dá acesso a diversas documentações. Você pode ter acesso à documentação do MongoDB, você vai ter acesso ao React, ao Superbase, LangGraph, OpenAI e por aí vai. Tem diversas documentações. Se a gente ver aqui, Terraform tem a documentação do Terraform. Se a gente vir aqui, o Kubernetes, a gente vai ter também a documentação do Kubernetes, aqui tudo atualizado. Inclusive, dá para você utilizar o Context 7 para colocar as suas próprias documentações.

**[04:24]** Certo? Então, cara, é um MCP fantástico que eu recomendo que você utilize aí no seu fluxo. Inclusive aqui nesse capítulo eu vou mostrar aqui um exemplo utilizando o Context Seven. Outro cara que é interessantíssimo é o Git MCP. O Git MCP ajuda você a trabalhar com o próprio Git. Você vai ter acesso aqui ao GitHub. certo mas você também vai ter acesso ao uso aqui do git certo então ele vai ajudar você a conectar os seus projetos trabalhar e com suas páginas e por aí vai esse cara que eu vou ser sincero pra vocês que é o que eu menos utilizo certo mas ele é bem legal outro cara que é muito legal é esse aqui ó que é o Playwright Quem não conhece o Playwright, meu inglês é fantástico, o Playwright é uma ferramenta utilizada para você criar testes de ponta a ponta, testes end-to-end. Com o Playwright você consegue criar scripts para acessar a interface de um projeto. Você vai conseguir codificar para criar robôs que vão clicar em uma página, que vão fazer navegação, que vão testar ali realmente uma aplicação, vão acessar ali a aplicação e fazer testes. E aí, dessa forma aqui, quando você tem um Playwright conectado ao IA, você consegue fazer com que o agente de IA faça testes de ponta a ponta no seu projeto.

**[06:11]** então esse cara aqui é um recurso cara fantástico iradíssimo eu ia falar aqui outra coisa mas ele é um recurso aqui fantástico beleza não poderia faltar também aqui uma recomendação de mcp para Kubernetes, ou seja, para acessar um cluster Kubernetes. Então, esse projeto aqui, MCP Server Kubernetes, é o MCP que faz essa conexão com o cluster Kubernetes e você consegue gerenciar, você consegue acessar recursos, você consegue consultar pod, consultar service e por aí vai. Depois do Kubernetes vem também um outro cara importante que é o Prometheus MCP Server, para você consultar as métricas de um Prometheus, para você fazer a execução de comandos para um QL, para consultar as métricas da sua aplicação.

**[07:04]** aplicação, do seu Cluster Kubernetes, do que você tiver armazenado ali no Prometheus. E aí, com isso, você consegue fazer com que a IA se conecte ao Cluster Kubernetes e ao Prometheus, utilizando aqui os dois MCPs. E aí, você consegue ter insights do que está acontecendo com a sua aplicação, como é que estão as métricas, consultar SLOs e por aí vai. Eu tenho aqui mais dois que eu vou disponibilizar para você, que é também o Browser MCP Server. Ele conecta aqui a IA ao seu browser para você automatizar testes, para você fazer ali testes de navegação e também para você utilizar para fazer consultas. Você pode botar a IA para consultar informações na internet e obter informações sobre algo que você esteja pesquisando. E aqui por último, eu tenho o MCP Server do Terraform, que dá acesso não só à documentação do Terraform, mas também a alguns recursos do Terraform.

**[08:15]** Até pouco tempo atrás, esse Terraform MCP Server, ele tinha só documentação realmente, mas no momento que eu tô gravando aqui, a HashCorp, ela fez algumas alterações, ela fez algumas atualizações que agora dá pra você conectar também alguns serviços do Terraform. A gente vai ver aqui esse cara futuramente na prática aqui, mas ele é bem interessante quando você tá trabalhando ali integrado com o Terraform, certo? Bom, esse aqui são alguns MCPs que eu quero que você veja, que você acesse, que vai estar aí embaixo na descrição do vídeo, e teste eles para você ver realmente como é que funciona, como é que você faz para utilizar. Pô Fabrício, mas legal, putz, agora eu sei como configurar, eu sei como achar MCP Servers, como é que eu faço para configurar isso e botar para rodar? A gente vai ver isso agora em seguida.

---

← [Repositórios MCP](../m04-model-context-protocol/dp20-m04-a05-repositorios-mcp.md) · [Usando MCP na Prática](../m04-model-context-protocol/dp20-m04-a07-usando-mcp-na-pratica.md) →
