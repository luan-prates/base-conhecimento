---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Cache"
aula: 9
titulo: "Cache com fingerprint"
duracao: "07:32"
status: transcrita
conteudo_id: 18344
video_id: "acbfaafb-2ef4-4a19-9908-ad91a49344a1"
temas: []
---

# Cache com fingerprint

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Cache](fc11-m05-cache.md)

← [Fingerprint de prompt e contexto](../m05-cache/fc11-m05-a08-fingerprint-de-prompt-e-contexto.md) · [O que é um modelo de embedding](../m05-cache/fc11-m05-a10-o-que-e-um-modelo-de-embedding.md) →

## Transcrição

**[00:01]** Bom, pessoal, e agora a gente vai começar a trabalhar com um conceito que as coisas agora começam a mudar, que é o conceito de fingerprint. Ou seja, hoje, quando a gente estava trabalhando com a parte da chave do nosso cache, nós estávamos pegando o quê? O texto normalizado. E nesse texto normalizado, a gente usava um hash para ele ali ser a nossa chave do nosso cache. Porém, novamente, toda vez que eu estou trabalhando com a IA, eu não posso partir do princípio que porque a pergunta é igual, porque bateu no meu cache, aquilo realmente é válido, porque eventualmente eu estou num contexto diferente. Às vezes o prompt mudou, as regras que eu tenho na minha aplicação, elas mudaram. O modelo que eu estou trabalhando, ele mudou, por exemplo. Então, o que eu fiz aqui? Eu tenho um runtime config, ou seja, por que é runtime?

**[00:53]** Toda hora que a minha aplicação sobe, essas informações vão subir junto. Então, eu estou colocando aqui o prompt é v1, as rules são v1, e o nome do meu fast, a capacidade do modelo que eu estou usando, é o fastmod, por exemplo. Então, eu poderia colocar qualquer nome de modelo, ou a versão do modelo, ou qualquer coisa desse tipo. E aqui, basicamente, eu continuo na mesma. Eu tenho a minha análise de ticket, o ticket request, mas olha só agora. Eu tenho mais dois modelos aqui para mim. Eu tenho um, que é o fingerprint, e se você perceber, o que tem no fingerprint? A versão do meu prompt, as regras que eu tenho, as versões das regras da minha aplicação, a capability do meu modelo e o texto normalizado. Porque vai ser baseado nesse cara aqui que eu vou conseguir gerar o hash.

**[01:42]** E aqui eu tenho a informação do meu cache, que é se teve um hit, qual foi a key que bateu, e qual foi o ID ali do fingerprint que a gente tem. Então, vamos ali para ficar um pouco mais simples ainda de a gente entender. Uma outra coisa que eu tenho aqui no modelo foi um config update, porque eu quero poder mudar em tempo de execução a versão... do meu prompt, das minhas rules, etc. Para quê? Para que eu não tenha que reiniciar o meu servidor para fazer essa alteração, porque se eu reiniciar, eu vou perder tudo que está na memória, porque até agora a gente está trabalhando com cache totalmente em memória. Então, antes eu tinha aqui o normalize text e eu tinha o build fingerprint. Agora, e o build cache key?

**[02:30]** O que acontece agora nesse momento é que esse build cache key que a gente sempre utilizou, ele vai fazer uma coisa antes, tá? Ele vai pegar a nossa fingerprint. E o que é a fingerprint, no final das contas? É o nosso model com todas as versões do prompt com a mensagem do cara. E agora, então, eu tenho, na realidade, um hash diferente. Ao invés de eu ter o hash que era baseado no nome da pergunta, da mensagem que era enviada, o meu hash agora é um conjunto... de informações aqui, e esse hash eu chamo de fingerprint. É um fingerprint porque ele é único e ele existe somente dentro daquele contexto. Se uma dessas variáveis acabar mudando, Esse hash muda completamente aqui para mim. Eu tenho meu log block e etc., Como eu tinha antes. E agora, o que eu tenho aqui?

**[03:24]** Eu tenho um novo endpoint chamado /barra/config para eu ver as minhas configurações. E eu tenho aqui um PUT para eu fazer uma alteração no meu config. E aqui, esse PUT é o que eu posso mudar no final das contas. Eu posso mudar o prompt version, as rules e o meu model capability. Ou seja, eu consigo mudar, Vamos imaginar que eu estou na minha aplicação, eu mudo o meu prompt. Opa, Então, significa que quando eu for chamar IA, Talvez o meu fingerprint agora seja diferente. Então agora, o que acontece? Quando eu estou dentro da minha aplicação, eu tenho aqui o meu fingerprint. Então, Eu peguei a mensagem, gerei meu fingerprint, e agora que eu tenho meu fingerprint, Eu gero a minha chave do meu cache baseada nesse fingerprint. E agora, basicamente, O que acontece é exatamente o que a gente já fez.

**[04:11]** Se essa aqui estiver no nosso cache, o que vai acontecer? Ele vai pegar os dados e vai ser um cache hit. Caso ele não encontre, o que ele vai fazer? Ele vai chamar o nosso modelo e vai logar Aqui como um cache miss e vai retornar as informações. A única coisa, nesse caso aqui, Que muda no ticket response é que eu estou trazendo as informações do cache, Que ele deu um hit false, Trouxe aqui e trouxe qual foi o fingerprint que ele foi utilizado. Então, nesse caso, o que acontece aqui para a gente? Se eu chegar aqui no meu teste .http, Eu vou fazer uma chamada aqui, deixa eu só reiniciar meu servidor de qualquer forma, Só para garantir que eu não tenho Nada enviesado na memória, então eu vou fazer a minha primeira chamada aqui, E beleza, então primeira chamada, deu um cache miss, tenho dúvidas sobre cobrança, A versão do prompt é versão 1, a rules é versão 1, A minha capacidade do modelo é Fast Model, aqui está a minha cache key, A quantidade de chamadas, a categoria e o tempo que ele demorou para chamar. Agora, O que eu vou fazer? Vou fazer uma segunda chamada aqui e pum, Bati nessa chamada e agora eu tive um cache hit.

**[05:28]** Porque é tudo a mesma coisa. Prompt, rules, Fast Model e tudo mais. Agora, o que eu vou fazer? Eu vou mudar a versão do meu prompt para a versão 2. Então, eu vou dar um send e se você olhar agora aqui, o meu prompt version é 2. E agora, o que eu vou fazer? Eu vou agora mandar a mesma mensagem. Mas com a versão do prompt como 2. Então, vou enviar agora. Quando eu enviei... Opa, espera um pouquinho. Aqui para baixo. Quando eu enviei, o que acontece? Ele deu um miss. Por quê? Porque agora o meu prompt é o V2. E se o meu prompt é o V2, Essa minha cache key não é a mesma. Porque o meu fingerprint mudou.

**[06:13]** Não é porque a minha mensagem é igual que esse cache é válido. Porque o prompt dele mudou. Se o prompt dele mudou, Pode ter mudado uma monte de regra onde talvez, ao invés de ser billing a categoria, Pode ser billing special, por exemplo. Então, Eu não posso utilizar um cache onde o fingerprint mudou. E essa é a grande sacada que eu acho que muita gente acaba deixando passar porque fica tentando cachear apenas as nossas respostas. Agora eu vou voltar aqui para o... Para a versão 1 do nosso prompt. Ou seja, agora o nosso prompt é a versão 1. Mudou aqui para o nosso prompt versão 1. Vou fazer a chamada agora. E agora você vai ver que eu tive o cache hit. E aqui na versão 1.

**[07:01]** Por quê? Porque essa versão estava cacheada. Mas agora como eu estou na versão 1 do meu prompt. Eu não vou ter problema porque isso já estava guardado. Beleza? Então, essa é a ideia agora que a gente fez. A gente trabalhou com fingerprints, onde a gente consolida diversas coisas numa única chave para que, se uma delas mudar, o nosso cache vai ter que ser refeito. A gente vai ter que ter mais uma chamada aí para a IA.

---

← [Fingerprint de prompt e contexto](../m05-cache/fc11-m05-a08-fingerprint-de-prompt-e-contexto.md) · [O que é um modelo de embedding](../m05-cache/fc11-m05-a10-o-que-e-um-modelo-de-embedding.md) →
