---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "AI Gateways"
aula: 5
titulo: "Compatibilidade - a primeira capacidade de uma AI Gateway"
duracao: "03:38"
status: transcrita
conteudo_id: 18289
video_id: "ca5459d5-3767-4007-b0f9-5e72e6a1f868"
temas: []
---

# Compatibilidade - a primeira capacidade de uma AI Gateway

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [AI Gateways](fc11-m03-ai-gateways.md)

← [Entendendo AI Gateway](../m03-ai-gateways/fc11-m03-a04-entendendo-ai-gateway.md) · [LiteLLM como primeira implementação da compatibilidade](../m03-ai-gateways/fc11-m03-a06-litellm-como-primeira-implementacao-da.md) →

## Transcrição

**[00:01]** Olá pessoal, tudo bem? No vídeo anterior a gente entendeu o conceito de AI Gateway, a gente falou sobre fronteiras arquiteturais, a gente falou inclusive também sobre como tudo isso pode mexer no processo e na arquitetura da sua aplicação. Agora, antes da gente entrar em uma ferramenta específica e etc, eu queria separar uma capacidade importante dessa ideia, que é a compatibilidade. Quando a gente fala em AI Gateway, muita gente já pensa em um monte de coisa ao mesmo tempo. Pensa em fallback, roteamento, controle de custo, dashboard, um monte de providers, chave por usuários, parte de aplicação e por aí vai. Tudo isso, na realidade... pode fazer parte de uma gateway mais madura.

**[00:52]** Mas nem sempre a evolução começa com todos esses recursos. Muitas vezes, a primeira necessidade é muito, muito, muito mais direta, que é fazer uma aplicação, conversar com diferentes modelos e providers sem ficar presa ao formato específico de cada um. Esse aí, então, é o papel da compatibilidade. Então, a compatibilidade é a capacidade de a gente oferecer uma interface mais uniforme para acessar providers diferentes. A aplicação faz uma chamada em um formato mais padronizado, uma camada intermediária entende o provider, traduz a request, adapta os parâmetros, envia a chamada para o destino correto e tenta devolver uma resposta num formato mais consistente.

**[01:38]** Então, nesse momento, a gente não está falando ainda de política completa da arquitetura. Nós não estamos aí decidindo se a resposta deve ser ali degradada. A gente não está definindo... Quando mandar para uma, sei lá, uma revisão humana, a gente não está falando de um processo assíncrono e também a gente não está discutindo toda a estratégia de observabilidade e segurança da aplicação. O que a gente está falando de um primeiro momento é um passo que é padronizar o acesso. E esse passo já muda bastante a arquitetura, porque se a aplicação consegue acessar providers diferentes para uma interface mais comum, você ganha mais liberdade para testar modelos, comparar custos, medir qualidade, trocar uma opção por outra e tudo mais. Mas a gente tem que ter um cuidado importante com isso.

**[02:25]** Compatibilidade não significa que todos os modelos são iguais. Um modelo pode ter um suporte melhor a tool calling, outro pode lidar melhor com JSON, outro pode ter uma janela de contexto maior, outro pode ter um comportamento com streaming, imagem, arquivos, embeddings ou reasoning. Então, uma camada de compatibilidade não apaga essas diferenças, ela só cria um ponto mais organizado para lidar com elas. Então, essa distinção é realmente importante e é importante a gente destacar isso. Porque antes de falar em um gateway, mesmo que manual, com políticas específicas, ou de um gateway totalmente de mercado, A gente precisa entender esse primeiro nível. Como que eu reduzo a fricção de conversar com múltiplos providers?

**[03:12]** E é exatamente aqui que ferramentas como o Lite LLM começam a aparecer. No próximo vídeo, A gente vai posicionar o Lite LLM dentro dessa evolução e entender por que ele é uma peça importante. Para a compatibilidade, Mas não representa também sozinho aqui toda aquela maturidade arquitetural de um AI Gateway. Então, vamos nessa.

---

← [Entendendo AI Gateway](../m03-ai-gateways/fc11-m03-a04-entendendo-ai-gateway.md) · [LiteLLM como primeira implementação da compatibilidade](../m03-ai-gateways/fc11-m03-a06-litellm-como-primeira-implementacao-da.md) →
