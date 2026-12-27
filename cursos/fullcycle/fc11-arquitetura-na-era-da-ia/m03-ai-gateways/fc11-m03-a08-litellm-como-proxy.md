---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "AI Gateways"
aula: 8
titulo: "LiteLLM como Proxy"
duracao: "03:08"
status: transcrita
conteudo_id: 18292
video_id: "43b6a289-009a-4398-a22d-d178df080d22"
temas: []
---

# LiteLLM como Proxy

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [AI Gateways](fc11-m03-ai-gateways.md)

← [LiteLLM na prática](../m03-ai-gateways/fc11-m03-a07-litellm-na-pratica.md) · [LiteLLM Proxy - Fluxo da requisição](../m03-ai-gateways/fc11-m03-a09-litellm-proxy-fluxo-da-requisicao.md) →

## Transcrição

**[00:01]** Olá pessoal, tudo bem? Até aqui a gente viu o LiteLLM com uma camada de compatibilidade. Agora a gente vai mudar o desenho da arquitetura e entender o que acontece quando a gente usa o LiteLLM no modo proxy. No modo SDK, a aplicação chama o LiteLLM dentro do próprio código, ou seja, a biblioteca está instalada na aplicação e é chamada a partir dali. No modo proxy, isso muda. O LiteLLM passa a rodar como um serviço separado e a aplicação, no final das contas, não chama mais uma biblioteca local. Ela faz uma requisição HTTP para o LiteLLM proxy e o proxy encaminha a chamada para o provider configurado. Então, esse fluxo passa a ser... A aplicação chama o LiteLLM proxy, o LiteLLM proxy chama o provider, o provider responde para o proxy, o proxy devolve a resposta para a aplicação e esse é o ponto principal. LiteLLM, ele deixa de ser apenas uma dependência da aplicação e passa a ser uma peça no caminho da requisição.

**[01:06]** E quando uma peça fica no caminho da requisição, ela pode começar a concentrar responsabilidades. Ela pode esconder as chaves reais dos providers, pode expor o nome dos modelos mais controlados, pode padronizar a forma como diferentes aplicações acessam a IA, ela pode registrar a forma de utilização, os limites, o roteamento. Centralizar a configuração. Então, a ideia aqui, na realidade, é nesse vídeo eu quero focar mais nessa mudança, na realidade, de topologia. Porque esse aqui que é o nosso salto arquitetural. Antes, cada aplicação podia carregar a sua própria lógica de integração e agora várias aplicações podem chamar o mesmo ponto central. Então, eu posso ter uma API na área de suporte, uma área de pagamentos e todos esses caras, sistemas... separados podem chamar o mesmo proxy. E na realidade, às vezes, ele nem precisa saber qual é o provider que está por trás.

**[02:04]** Ele chama esse proxy e o proxy toma conta de todo o resto. Então, a grande sacada em tudo isso é que reduz pra caramba o nosso impacto no código. Mas o mais importante não é só reduzir código. O mais importante é que a arquitetura possa ter uma fronteira central para chamadas da IA. Só que essa fronteira ainda precisa ser entendida por dentro, tá? Quando uma requisição chega no LiteLLM Proxy, ela precisa ser autenticada. O proxy precisa validar a chave, entender qual modelo foi pedido, verificar permissões, aplicar limites e depois decidir para onde vai mandar essa chamada. A gente não vai entrar em todos esses detalhes agora, mas o objetivo desse vídeo era apenas o quê?

**[02:50]** Fixar esse novo desenho. Que o LiteLLM como SDK roda dentro da aplicação e o proxy roda fora da aplicação e passa a ser chamado como HTTP. Então, no próximo vídeo a gente vai abrir um pouco melhor esse fluxo para entender como é que funciona todas as requisições.

---

← [LiteLLM na prática](../m03-ai-gateways/fc11-m03-a07-litellm-na-pratica.md) · [LiteLLM Proxy - Fluxo da requisição](../m03-ai-gateways/fc11-m03-a09-litellm-proxy-fluxo-da-requisicao.md) →
