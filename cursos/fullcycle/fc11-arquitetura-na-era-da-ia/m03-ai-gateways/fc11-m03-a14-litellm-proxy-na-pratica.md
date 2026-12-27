---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "AI Gateways"
aula: 14
titulo: "LiteLLM Proxy na prática"
duracao: "07:16"
status: transcrita
conteudo_id: 18325
video_id: "35c38ac3-6938-492e-9ffa-f164d20a995c"
temas: []
---

# LiteLLM Proxy na prática

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [AI Gateways](fc11-m03-ai-gateways.md)

← [Resiliência - timeout, retry e fallback](../m03-ai-gateways/fc11-m03-a13-resiliencia-timeout-retry-e-fallback.md) · [LiteLLM Proxy na prática - parte 2](../m03-ai-gateways/fc11-m03-a15-litellm-proxy-na-pratica-parte-2.md) →

## Transcrição

**[00:00]** Bom pessoal, e agora a gente chega numa parte interessante, né? Sobre a utilização do LiteLLM, mas como proxy, né? Nos exemplos que eu mostrei antes, basicamente a gente usava o SDK do LiteLLM para que nós não precisássemos usar diretamente um SDK específico de cada provider, onde geraria um acoplamento um pouco maior, certo? Agora, a nossa ideia aqui, ela já é um pouco diferente. Por quê? Porque nós vamos ter a nossa aplicação, mas ao mesmo tempo nós vamos ter o proxy do LiteLLM configurado, tá? Então, eu botei esse comentário aqui pra ficar um pouco melhor pra você entender. Então, eu vou ter a minha aplicação Python, tá? Que é esse main.py que eu tô.

**[00:48]** Esse cara vai fazer uma chamada pro LiteLLM proxy, tá? E o LiteLLM proxy vai fazer a chamada pra OpenAI. Mas tem algumas coisas interessantes. Para que a aplicação Python consiga chamar o LiteLLM Proxy, esses caras aqui precisam estar autenticados. Então, da mesma forma que eu tenho uma chave para a minha aplicação falar com a OpenAI, eu tenho que ter uma chave para a minha aplicação Python poder falar com o LiteLLM. Porque o LiteLLM Proxy aqui, ele funciona como se ele fosse uma espécie de OpenAI, aqui nesse momento, tá? Então, o que eu fiz aqui nesse caso? Eu tenho um docker-compose.yaml, tá? E a ideia é que esse docker-compose, o que ele vai fazer?

**[01:36]** Ele pega uma variável de ambiente, que é openai-key, que a gente precisa, e aqui do liteLLM-master-key, que vai ser aqui do proxy que a gente vai precisar utilizar, tá? E a gente sobe... esse serviço na porta 4000, que é padrão, mas eventualmente você pode escolher uma outra porta caso você precise, tá? Então, a ideia principal aqui é, um, injetar qual que vai ser a API aqui da OpenAI, porque quem vai saber agora os dados daqui da OpenAI não vai ser mais a minha aplicação, vai ser o proxy. Então, eu estou passando essa chave para esse proxy. E também uma outra chave que o meu proxy tem que ter, que é a chave dele mesmo, que vai servir como autenticação para a minha aplicação conseguir se autenticar.

**[02:23]** Então, essa que é a ideia principal. Somente para você saber, eu já deixei, já dei um app no Docker Compose, então ele está rodando já na minha porta 4000, e eu só queria mostrar algumas coisinhas aqui interessantes para você. Em relação ao proxy... É bem simples você configurar, tá? Eu tenho um arquivo aqui chamado config.yml e aqui, basicamente, eu tenho uma lista de modelos. Nesse momento, eu tenho apenas, nesse caso aqui, uma lista, tá? Então, se você olhar que interessante é, eu coloco o model name, que eu chamei de developer assistant, aí eu passo os parâmetros que eu quero. Por exemplo, o LiteLLM Params, eu estou dizendo que ele vai utilizar a OpenAI GPT-4.1 Mini para chamar o GPT-4.1 Mini e vou passar a chave da OpenAI aqui nesse caso também.

**[03:17]** E por que eu estou dizendo isso? Porque essa configuração é do meu proxy. Mas o mais interessante é que eu criei uma espécie de Apelido agora aqui no meu proxy chamado Developer Assistant. Então, A partir de agora, a minha aplicação... main.py, ela não precisa mais saber que eu estou usando o GPT-4.1 mini. O que eu sei é que eu tenho um cara chamado Developer Assistant. E é em cima desse cara que eu vou me comunicar. Como lá no proxy vai ser configurado, aí o problema não é meu. É basicamente isso, tá? Agora tem alguns aspectos que eu queria deixar mais claro aqui para você, que é o seguinte. Se você olhar, eu estou importando, tá? O SDK da OpenAI. E aqui que pode gerar um pouco de confusão para você, porque eu falei, a ideia é a gente não ficar preso à OpenAI.

**[04:08]** Mas na realidade, isso aqui tem um motivo, não é obrigatório. O LiteLLM, ele usa a compatibilidade, toda a base de compatibilidade dele, baseado no SDK da OpenAI. Então, o que eu posso dizer é que o SDK da OpenAI, ele é uma camada bem importante, vamos dizer assim, de compatibilidade, para o proxy do LightLM. Então, isso significa que, na maioria das vezes que você quiser utilizar o proxy do LightLM, você pode sim utilizar o SDK diretamente da OpenAI. Ah, Wesley, mas se eu for usar o Gemini? Não tem problema. Por quê? Porque quando a gente bater no proxy, mesmo usando o SDK da OpenAI, o proxy vai fazer toda a conversão que ele precisa para chamar o Gemini na hora que a gente precisar, ou para chamar o cloud na hora que a gente precisar.

**[05:01]** Eu vou mostrar isso para vocês daqui a pouco. Por outro lado, caso eu não queira utilizar por qualquer motivo, por exemplo, o SDK da OpenAI, eu posso chamar e utilizar diretamente o SDK do próprio LiteLLM. E aí eu não estou dependendo de SDK de ninguém. O grande ponto aí no meio da história é que... Se eu chamo diretamente o SDK do LiteLLM, a ideia é que qualquer mudança que eu queira fazer, mais específica de um modelo ou do outro, eu vou ter que fazer mais mudanças nesse código. Então, normalmente, o que o pessoal acaba fazendo é utilizar o OpenAI SDK como base, independente do modelo.

**[05:50]** Ou, se você quiser, você pode usar o Light LLM chamando. E aquelas diferenças entre um modelo e outro, tá? Elas existem. E aí, nesse caso, o que normalmente é feito? O Light LLM tem algumas configurações que você pode dropar alguns parâmetros ou adicionar alguns parâmetros. Adicionar parâmetros adicionais foi uma boa ideia, né? Mas adicionar alguns parâmetros na chamada para que esses parâmetros sejam passados para o modelo correto. Mas perceba. Uma vez que você começa a fazer isso, você já está entrando naquele mundo de ficar amarrado especificamente a um modelo. Então, se eu estou configurando o LightLLM, utilizando o proxy, passando dados específicos, sei lá, do cloud, Significa que o meu proxy quase que não é um proxy.

**[06:39]** Porque eu estou tendo que configurar coisas específicas do Cloud. Obviamente, tá? Que esse proxy a gente pode fazer de uma forma bem configurada, que tenha camadas baseadas realmente em modelos mais intencionais e camadas mais abstratas que podem utilizar qualquer tipo de modelo, Então tudo tem a sua exceção. Mas o importante é você entender essa ideia principal, Tá? No próximo vídeo eu vou terminar de olhar esse programa aqui com você, A gente vai fazer a execução e depois a gente vai continuar e fazer uma progressão até alguns momentos interessantes da utilização desse proxy. Então vamos nessa.

---

← [Resiliência - timeout, retry e fallback](../m03-ai-gateways/fc11-m03-a13-resiliencia-timeout-retry-e-fallback.md) · [LiteLLM Proxy na prática - parte 2](../m03-ai-gateways/fc11-m03-a15-litellm-proxy-na-pratica-parte-2.md) →
