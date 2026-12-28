---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Cache"
aula: 7
titulo: "Cache exato com cache-aside"
duracao: "04:56"
status: transcrita
conteudo_id: 18342
video_id: "483166ea-88a7-430b-ab9c-7adf7685acdc"
temas: []
---

# Cache exato com cache-aside

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Cache](fc11-m05-cache.md)

← [Cache de resposta em chamadas de IA](../m05-cache/fc11-m05-a06-cache-de-resposta-em-chamadas-de-ia.md) · [Fingerprint de prompt e contexto](../m05-cache/fc11-m05-a08-fingerprint-de-prompt-e-contexto.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora a gente começou a evoluir em relação a isso. No vídeo anterior, a gente tinha basicamente porão ali a nossa chamada simplesmente para o modelo sem fazer cache algum. Agora, basicamente, o que nós temos? É o mesmo programa, porém, nós criamos duas coisas importantes aqui. Primeira coisa, eu criei uma função chamada normalizeText. O que esse cara faz? Ele deixa tudo em letra minúscula e deixa um espaçamento para caso você tenha mais de um espaço dentro de uma pergunta, dentro de uma mensagem. Ou seja, a ideia é normalizar todo o texto que chega ali. E a segunda função que eu tenho aqui é o build cache key. Basicamente, o que ele vai fazer?

**[00:46]** Ele vai pegar para a gente esse texto normalizado e vai gerar um hash em cima disso. Por quê? Porque sempre que o texto for igual, eu garanto que o hash vai ser o mesmo. Ou seja, o hash ali vai ser uma chave. Então, quando acontecer isso, no final das contas, vai ficar mais fácil para eu conseguir fazer o meu processo simplório, simples de cache, tá? Somente para você saber aqui, eu criei um log block aqui, é somente para a gente conseguir mostrar os logs de uma forma mais agradável aí para todo mundo, tá? Então, nesse nosso caso agora, olha. Tem o mesmo esquema, fazendo a chamada ali, a cache count, mas agora aqui eu tenho o meu cache, tá? E o meu cache em memória, ou seja, um dicionário onde entra uma string que vai ser o meu hash, certo? E o dicionário, no final das contas, que eu vou ter em seguida, é o resultado da minha análise ali de ticket, tá? Então, qual que é a ideia principal? Eu vou fazer a chamada...

**[01:49]** Eu vou normalizar o texto e eu vou construir o meu hash aqui daquela minha pergunta. Vou iniciar a minha contagem e vou perguntar o seguinte, olha, se aqui que eu tenho agora existe no cache, então ele vai falar o seguinte, opa, eu tenho essa versão cacheada, então deixa eu pegar o valor do ticket análise que está lá no cache aqui para mim. E daí ele inicia a contagem. Loga tudo isso para que a gente consiga ver melhor e retorna o resultado. Agora, caso isso não aconteça, o que a gente tem? Eu vou chamar a IA agora aqui, vou ter o tempo que ela demorou também, vou somar um na minha contagem e vou adicionar aquela aqui que eu construí lá em cima no meu cache.

**[02:42]** E vou colocar o resultado da minha análise no cache. Então, a primeira vez, basicamente, o que eu tenho é, se já existe no cache, eu trago do cache. Caso não, eu coloco essa aqui no cache, e aqui eu estou logando, de forma geral, para a gente ver na tela como é que fica tudo isso aqui. E aí, não muda nada em relação ao ticket response. Então, o que eu vou fazer agora? Eu vou aqui no meu teste .http, e vou fazer aqui a minha chamada. Então, eu vou lá. Primeira chamada, tem que chamar a IA, porque eu não tenho nada em cache. Então, se você olhar agora, cache miss, IA chamada. Então, eu tenho o ticket, O texto normal, normalizado, a minha cache key, A quantidade de calls para a minha IA, A categoria billing e o tempo que ele demorou aqui para executar.

**[03:33]** Agora, se eu chego novamente agora aqui e faço a mesma pergunta, vamos lá. Olha só que interessante, eu tenho um cache hit. Ou seja, a resposta bateu no cache, A IA não foi chamada, a cache key exatamente a mesma que o anterior, Porque a pergunta era exatamente a mesma, a AI calls é 1, Porque ele tinha chamado na primeira vez o billing, E o tempo praticamente veio 0 milissegundos, Porque ele trouxe muito rápido. Beleza? Agora, O que acontece? Eu vou chegar agora aqui, E eu vou mandar a mesma intenção aqui, tá? Mas com espaços aqui em letras maiúsculas e coisas desse tipo. Olha só o que vai acontecer. Bati e agora eu tenho ainda o cache hit. Por quê? Mesmo que eu tenha tido a pergunta escrita um pouquinho diferente, Quando eu normalizei a pergunta, Ela acabou vindo igual e eu tenho agora aqui de novo um cache hit.

**[04:28]** Ou seja, eu consegui utilizar o chat. Se eu tivesse feito uma mudança, colocasse, por exemplo, Um A aqui na frente, o hash, Ele muda, né? E aí, ele vai ter que chamar a IA aqui pra gente, E daí teve outra chamada aqui pra gente. Então, Isso aqui foi a forma mais simples de a gente trabalhar com cache, Com IA, mas isso aqui não é nenhuma novidade se você já trabalhou com cache antes, Tá? Mas a gente vai avançar e vamos seguindo daqui pra cá.

---

← [Cache de resposta em chamadas de IA](../m05-cache/fc11-m05-a06-cache-de-resposta-em-chamadas-de-ia.md) · [Fingerprint de prompt e contexto](../m05-cache/fc11-m05-a08-fingerprint-de-prompt-e-contexto.md) →
