---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Cache"
aula: 24
titulo: "Prompt Caching na prática"
duracao: "07:06"
status: transcrita
conteudo_id: 18359
video_id: "5cf1d30c-0c6e-4dbd-bb1d-d053ca226d56"
temas: []
---

# Prompt Caching na prática

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Cache](fc11-m05-cache.md)

← [Como OpenAI, Anthropic e Gemini tratam prompt caching](../m05-cache/fc11-m05-a23-como-openai-anthropic-e-gemini-tratam-prompt.md) · [Código-fonte](../m06-rag/fc11-m06-a01-codigo-fonte.md) →

## Transcrição

**[00:00]** Bom pessoal, para que a gente consiga ver um pouquinho melhor como isso funciona em relação ao cache do provider, basicamente eu tenho a mesma aplicação aqui, mas a diferença é que meu prompt inicial, o system prompt, ele é bem grande. Ou seja, eu vou fazer ele passar de 1024 tokens para esse cara poder ser cacheado. E o que acontece aqui? Basicamente, eu configurei a LLM aqui, ChatGPT OpenAI, temperatura zero. Passei aqui uma prompt cache key. A OpenAI não tem isso necessariamente como padrão, mas qualquer dado que venha por ali, ele pode entrar com um parâmetro adicional. E aqui, de forma geral, eu estou querendo receber a mensagem de forma crua, para que eu tenha as informações que eu receba ali do provider.

**[00:48]** Agora, qual que é o grande ponto aqui? Ele vai fazer a chamada, vai ser basicamente tudo igual ao que a gente estava trabalhando. Mas aqui eu vou trazer para que você consiga olhar quais são as informações que a gente está conseguindo dar o hit no provider, quanto de token a gente conseguiu aproveitar e coisas desse tipo. Então eu estou em input tokens, output tokens e o cached tokens e o hit. Se teve um cache hit nesse caso ali para a gente. Então, como é que vai funcionar no final das contas tudo isso? Eu vou executar aqui. Então, eu tenho um provider cache .http. E aqui em cima, eu vou dar um send request. Então, vamos lá. Mandei o send request. Ele vai mandar. E olha só.

**[01:38]** Tenho dúvidas sobre cobrança e etc. Input tokens 1265. Cache read. Zero, o prefixo ainda não estava no cache provider. Output tokens 40, ou seja, ele teve 40 na saída gerada. Result, o billing, confiança de 0.95, ok? E o tempo que ele demorou aqui para trazer o resultado. Beleza? Agora, o que eu vou fazer? Eu vou aqui e vou executar uma chamada, mas com uma mensagem diferente. Perceba que a mensagem é diferente. Uma era, eu tenho dúvidas, outra eu não consigo acessar a minha conta. Vou enviar esse request. Olha agora o que acontece aqui para mim. Provider cache hit. OpenAI reaproveitou o prefixo. Então, não consigo acessar a minha conta.

**[02:25]** Eu tive 1256 input tokens, cache read 1152. Ou seja, 92% do input eu tive desconto. E o output token é 31, account e etc. E olha o tempo que ele demorou para retornar aqui para mim. 822 milissegundos contra... 1 segundo e 421. Ou seja, basicamente, foi muito mais rápido em relação a tudo isso. E aqui, eu posso continuar fazendo. Por que isso, de forma geral, faz com que a chamada seja muito mais rápida, de forma geral? Porque, simplesmente, ele está reaproveitando aquele system prompt inicial. Mesmo que a minha pergunta esteja mudando...

**[03:13]** A parte variável dela é no final. O início, o meu System Prompt, ele é igual todas as vezes. Aí nesse momento, a OpenAI começa a fazer essa utilização. Eu vou dar um exemplo aqui para você. Vou reiniciar aqui a minha aplicação. Antes de reiniciar a minha aplicação, eu quero ir aqui no meu System Prompt. E no meu System Prompt, eu vou mudar aqui o início dele. Vou colocar assim, você traço. Ou seja, você concorda comigo que a partir de agora... Não sei o que eu abri outra janela aqui sem querer. Eu não sei se você concorda comigo, mas a partir de agora... Deixa eu fechar esse cara aqui.

**[04:01]** Eu não sei se você concorda comigo, mas a partir de agora, Aquele... Eu tenho que dar um VNV de novo aqui. Vamos lá. Vamos lá. Então, vamos lá. A partir de agora, Se eu executar esse cara novamente, olha só, ele deu zero de cache read novamente. Por quê? Porque eu mudei o início do meu prompt. Como o meu prompt inicial era diferente, ele não conseguiu reaproveitar absolutamente nada ali do meu cache. Se eu chegar agora aqui no meu provider cache, e eu vou tentar mudar aqui um pouquinho mais para o final, nessa parte de confiança, eu vou colocar... e vou colocar um exclamação, deixa eu rodar esse cara agora aqui novamente.

**[04:56]** Vamos ver. Vou rodar. Ele deu zero aqui de cache read. Ou seja, eu invalidei esse cara novamente. Então, eu não sei se você conseguiu perceber, mas que a grande sacada aqui é a OpenAI, nesse caso, ela faz esse processo automaticamente, tá? Se você for trabalhar... com Gemini, tá? Se você for trabalhar com Anthropic, cada um trabalha de uma forma diferente, tá? O Gemini você consegue falar que esse conteúdo é cacheável, depois você consegue pegar o ID daquele cara e atribuir à sua mensagem. O da Anthropic, ele trabalha diferente, mais com os blocos que você coloca um cache control, mas a questão aqui é que eu queria que você entendesse que eu consigo combinar o provider cache com o meu cache local, com o meu cache semântico e tudo isso trabalhando em conjunto.

**[05:49]** E tudo é cache. O grande ponto de tudo isso é como que eu olho para isso. Então, eu tenho o cache da aplicação. onde eu consigo ter a minha parte de cache e memória, o banco de dados na parte semântica, eu posso ter o cache, inclusive, no proxy, e eu tenho o cache também no provider, e, eventualmente, o meu próprio framework, eu consigo também fazer com que ele cacheie algumas coisas para mim, para eu não ter que ficar fazendo muita coisa manual. Então, tudo é cache, mas com prismas completamente diferentes. E eu acho que o grande aprendizado está nesse... nesse módulo que a gente falou sobre cache é que a gente não pode colocar cache com IA dentro de tudo do mesmo saco, ok? Ou seja, a gente tem formas diferentes de trabalhar com objetivos diferentes e todos eles podem ser utilizados em conjunto na maioria das vezes.

**[06:45]** O importante é você ter noção do que é possível e do que não é possível fazer e principalmente que você entenda Quando e como você deve utilizar determinada estratégia. Fechou? Era isso aí, galera, que eu queria passar. Um grande abraço aí para vocês e até a próxima.

---

← [Como OpenAI, Anthropic e Gemini tratam prompt caching](../m05-cache/fc11-m05-a23-como-openai-anthropic-e-gemini-tratam-prompt.md) · [Código-fonte](../m06-rag/fc11-m06-a01-codigo-fonte.md) →
