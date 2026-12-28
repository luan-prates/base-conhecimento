---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "AI Gateways"
aula: 9
titulo: "LiteLLM Proxy - Fluxo da requisição"
duracao: "03:27"
status: transcrita
conteudo_id: 18293
video_id: "a49b1135-0fc8-4781-b0ee-bc15759e695b"
temas: []
---

# LiteLLM Proxy - Fluxo da requisição

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [AI Gateways](fc11-m03-ai-gateways.md)

← [LiteLLM como Proxy](../m03-ai-gateways/fc11-m03-a08-litellm-como-proxy.md) · [LiteLLM Proxy e Router](../m03-ai-gateways/fc11-m03-a10-litellm-proxy-e-router.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Aí nos vídeos anteriores, a gente acabou vendo que o Lite LLM Proxy, ele muda o desenho da arquitetura e ele deixa de ser apenas uma biblioteca dentro da aplicação e passa a ser um serviço separado, né? Agora, vamos olhar para o fluxo de uma requisição por dentro. Imagina que uma aplicação, ele precisa chamar um modelo. Em vez de chamar diretamente o provider, ele envia uma requisição HTTP para o Lite LLM Proxy. Essa requisição normalmente vai como um Bearer Token, como autorização, né? Só que esse token, ele não precisa ser a chave real da OpenAI, da Anthropic, da Google, da AWS ou de qualquer outro provider. Ele pode ser uma chave virtual criada pelo próprio LiteLLM.

**[00:47]** Então, esse conceito, ele é muito importante, por quê? A Virtual Key funciona como uma chave de acesso emitida pela Gateway. A aplicação usa essa chave para chamar o LiteLLM Proxy e o proxy por trás das credenciais reais usando... usando pelos providers. Então, a aplicação não precisa agora carregar a chave real do provider, ela carrega uma chave controlada pelo Lite LLM. E isso já muda bastante a segurança, a parte de governança, porque agora você pode criar uma chave para uma aplicação específica, outra para um outro time, outra para um outro ambiente, outra para um outro serviço interno, outra para um agente, etc. Então, quando a requisição chega no Lite LLM Proxy, ele valida essa Virtual Key.

**[01:34]** Ele verifica se essa aba existe, se ela está ativa, se está dentro do budget, ou seja, do orçamento, se pode acessar aquele modelo, se não ultrapassou nenhum dos limites configurados e tudo mais. Então, essa verificação, inclusive, ela pode usar cache em memória, pode usar um Redis, um banco de dados, depende da configuração. Em produção isso importa porque você não vai querer transformar cada requisição em uma sequência pesada de leitura no banco de dados. E depois da chave entram os rate limits. Aqui... a gente já está falando de limites como requests por minuto e tokens por minuto. Então, esses limites podem existir em níveis diferentes. Pode existir limite global do servidor, um limite por Virtual Key, um limite por usuário ou um limite por time, por exemplo.

**[02:21]** Isso é importante porque a IA tem uma característica diferente de muitas chamadas tradicionais. Quando você chama uma API comum, normalmente você se preocupa com latência, throughput e disponibilidade. Com IA, além disso, você passa a se preocupar com custo, com token, com cota de providers, com risco que uma feature tem de consumir muito mais do que ela deveria. Então, o rate limit e o budget, eles não são detalhes operacionais soltos. Eles viram parte da arquitetura e de controle. Depois que o proxy valida essa chave, o budget, os limites e as requisições, elas acabam chegando ali nos endpoints internos do Lite LLM Proxy, e esses endpoints podem ser compatíveis com as chamadas como chat completions, embeddings, responses e outros recursos aí suportados. Então, a partir daí, A requisição é encaminhada para uma peça central, que é o famoso router, ok? E no final das contas, No próximo vídeo a gente continua para você entender como é que esse esquema de roteamento funciona.

---

← [LiteLLM como Proxy](../m03-ai-gateways/fc11-m03-a08-litellm-como-proxy.md) · [LiteLLM Proxy e Router](../m03-ai-gateways/fc11-m03-a10-litellm-proxy-e-router.md) →
