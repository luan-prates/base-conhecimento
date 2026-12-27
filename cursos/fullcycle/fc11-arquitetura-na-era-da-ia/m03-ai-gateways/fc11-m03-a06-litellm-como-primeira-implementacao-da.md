---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "AI Gateways"
aula: 6
titulo: "LiteLLM como primeira implementação da compatibilidade"
duracao: "03:13"
status: transcrita
conteudo_id: 18290
video_id: "962dd519-5f7e-413e-baa5-8160c61b1209"
temas: []
---

# LiteLLM como primeira implementação da compatibilidade

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [AI Gateways](fc11-m03-ai-gateways.md)

← [Compatibilidade - a primeira capacidade de uma AI Gateway](../m03-ai-gateways/fc11-m03-a05-compatibilidade-a-primeira-capacidade-de-uma-ai.md) · [LiteLLM na prática](../m03-ai-gateways/fc11-m03-a07-litellm-na-pratica.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior a gente separou uma parte importante de Capability, uma parte de capacidade dentro da ideia de AI Gateway, que é a parte de compatibilidade. Agora a gente vai olhar para uma ferramenta que implementa muito bem essa primeira etapa, que é o LightLLM. E aqui eu quero que você enxergue o LightLLM do jeito certo dentro dessa nossa sequência, dessa nossa linha de raciocínio. Ele não entra nesse módulo como mais uma biblioteca para chamar IA. Também ele não entra como uma resposta final para todos os problemas arquiteturais que a gente vai ter que discutir. Ele entra como um primeiro passo prático para tirar a aplicação do acoplamento direto com os providers. Ou seja... O LightLLM nos ajuda a sair daquele cenário onde cada integração conhece de mais um provider que está chamando.

**[00:48]** A aplicação deixa de depender tanto do SDK específico, do formato específico e da parte, da diferença de integração entre os modelos. Então, esse que é o papel dele nesse momento. Então, ele cria uma interface mais comum para as chamadas de AI e por baixo... ele faz a tradução para o provider real. Então, quando você troca ou compara modelos, a mudança tende a ficar muito mais controlada. Mas o mais importante aqui é entender o posicionamento arquitetural. O LightLLM pode aparecer em dois formatos. O primeiro é como SDK, rodando dentro da nossa própria aplicação. Nesse caso, ele funciona como uma camada local de compatibilidade. A aplicação ainda carrega a dependência, ainda executa a chamada a partir do próprio código, mas já não conversa diretamente com cada SDK de provider.

**[01:39]** E esse é o caminho mais simples para a gente começar. Agora... O segundo formato é como proxy. Nesse caso, o LightLLM roda como um serviço separado. A aplicação passa a chamar esse serviço via HTTP e aí começa a se aproximar mais de uma AI Gateway, porque ele deixa de ser apenas uma dependência local e passa a ser uma fronteira centralizada. E essa diferença vai guiar a gente bastante nos próximos vídeos. Primeiro, a gente tem que olhar o LightLLM como SDK. Então, a pergunta aqui é... O que eu ganho quando o LightLLM dentro da minha aplicação vai me ajudar, ou seja, sem criar uma infraestrutura nova? E depois a gente vai olhar o LightLLM como um proxy e a pergunta muda. O que acontece quando essa camada sai da aplicação e vira um ponto central para várias chamadas de IA? Então, essa sequência é importante porque evita ali uma bela de uma confusão.

**[02:32]** Então, se eu uso o LightLLM como SDK, eu melhoro a integração local. Se eu uso o LightLLM como proxy, eu começo a criar uma camada compartilhada de acesso. E se eu preciso de regras específicas de produto, como fallback semântico, degradação, revisão humana ou decisões de caso de uso, aí a gente já entra num outro nível de arquitetura. O grande ponto desse vídeo aqui é simples, o LightLLM é a primeira ferramenta que a gente vai usar para materializar essa ideia de compatibilidade, mas também ele não fecha toda a nossa conversa sobre AI Gateway, mas no final das contas ele vai aí criar uma base muito boa para a gente conseguir avançar, beleza? Então, vamos nessa!

---

← [Compatibilidade - a primeira capacidade de uma AI Gateway](../m03-ai-gateways/fc11-m03-a05-compatibilidade-a-primeira-capacidade-de-uma-ai.md) · [LiteLLM na prática](../m03-ai-gateways/fc11-m03-a07-litellm-na-pratica.md) →
