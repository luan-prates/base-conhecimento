---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "AI Gateways"
aula: 15
titulo: "LiteLLM Proxy na prática - parte 2"
duracao: "03:11"
status: transcrita
conteudo_id: 18326
video_id: "5963e3bb-f3c9-4bd5-8bc3-a1167bbd4ce9"
temas: []
---

# LiteLLM Proxy na prática - parte 2

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [AI Gateways](fc11-m03-ai-gateways.md)

← [LiteLLM Proxy na prática](../m03-ai-gateways/fc11-m03-a14-litellm-proxy-na-pratica.md) · [Adicionando e alternando modelos no Proxy](../m03-ai-gateways/fc11-m03-a16-adicionando-e-alternando-modelos-no-proxy.md) →

## Transcrição

**[00:00]** Bom, pessoal, no vídeo anterior, a gente estava falando sobre a utilização do proxy com o LiteLLM. Então, nesse caso aqui, somente para a gente olhar, o que eu fiz? Eu criei uma variável aqui chamada Developer Assistant, e se você olhar, o nome dessa variável aqui, ela está sendo considerada o nome do meu modelo. Então, ao invés de eu passar aqui GPT /... OpenAI / GPT 4.1 mini, etc., eu estou passando esse cara, porém, no meu proxy, eu estou dizendo que esse cara utiliza esse modelo. É basicamente isso que está acontecendo aqui. E aí a gente tem um padrão, né? O que é uma AI Gateway e por que ela é importante nas aplicações como IA?

**[00:48]** Então, a minha pergunta principal e o System Prompt que eu já tinha. E agora, galera, que é a parte que vem interessante no meio da história, tá? Porque aqui é onde eu vou fazer a chamada. Então, se você perceber, eu estou instanciando diretamente o SDK da OpenAI, tá? Mas, se você olhar, eu estou passando a base URL, ou seja, fazendo uma substituição da URL padrão da OpenAI e chamando o quê? O meu proxy, tá? E, ao invés de eu passar aqui, aqui da OpenAI... eu estou passando aqui do meu proxy. Se você for olhar o meu .env aqui, o que acontece? Você vai ter a minha key aqui da OpenAI e você vai ter a key do meu Lite LLM Master, tá?

**[01:37]** Então, eu tive uma sorte aqui, inclusive, que vocês não conseguiram ver completamente a minha API aqui da OpenAI, mas tudo bem. Então, o que acontece? Quando eu estou aqui, eu vou fazer a chamada para o proxy. O proxy vai pegar a minha questão aqui, juntar com a minha pergunta principal, e aí eu vou fazer a própria assinatura comum da OpenAI, que é o chat, completions create, system prompt, a pergunta, e aí eu tenho o resultado, o modelo, a pergunta e a resposta. Então, vamos executar esse cara aqui para a gente ver. Então, vamos lá, pythonman.py, deixa ele executar, e maravilha. Então, se você olhar agora, o model que está aqui para mim é o Assistant.

**[02:27]** E antes, quando a gente olhou a utilização com o OpenAI, o model tinha que ser aqui o modelo da OpenAI. Então, a gente não precisa mais. Então, eu tenho o model, a pergunta padrão. Se eu passasse entre aspas, ele traria a pergunta que eu quisesse. E aqui está a resposta que ele acabou trazendo. Então, entenda que a minha aplicação não tem ideia de qual modelo está sendo chamado. O que ela sabe é que o modelo que está disponível para ela é esse Developer Assistant e ela confia que esse Developer Assistant vai ser o melhor modelo para ela naquele momento. Fechou? No próximo vídeo a gente vai avançar e vamos para um próximo passo, ele é bem sutil, mas a gente vai começar a ver como essas coisas começam a evoluir.

---

← [LiteLLM Proxy na prática](../m03-ai-gateways/fc11-m03-a14-litellm-proxy-na-pratica.md) · [Adicionando e alternando modelos no Proxy](../m03-ai-gateways/fc11-m03-a16-adicionando-e-alternando-modelos-no-proxy.md) →
