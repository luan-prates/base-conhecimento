---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Integração contínua"
modulo: "Iniciando com CI"
aula: 3
titulo: "Fazendo github actions não passar"
duracao: "05:46"
status: transcrita
conteudo_id: 6782
video_id: "84a025b0-ac6e-42c5-843f-7eb890c57b76"
temas: []
---

# Fazendo github actions não passar

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Integração contínua](../f304-integracao-continua.md) › [Iniciando com CI](f304-m03-iniciando-com-ci.md)

← [Criando primeiro workflow](../m03-iniciando-com-ci/f304-m03-a02-criando-primeiro-workflow.md) · [Ativando status check](../m03-iniciando-com-ci/f304-m03-a04-ativando-status-check.md) →

## Transcrição

**[00:00]** Bom pessoal, agora a gente vai começar a brincar com todo esse código que a gente está criando, para quê? Para que nós possamos entender todo, explorar esse ecossistema do GitHub Actions de forma geral. Então o que eu vou fazer? Vamos imaginar agora que eu quero fazer uma modificação aqui na minha aplicação. Eu vou mudar de soma para maiúsculo para soma para minúsculo, legal? E eu vou fazer com que o meu teste não passe, porque aqui o meu teste está usando soma maiúscula. Então eu vou chegar aqui, vou adicionar essa alteração, vou colocar aqui que eu vou falar que é uma nova feature, por exemplo. Eu vou falar que não tem um escopo, vou falar que está nada e vou colocar aqui, um publish soma function, estou dando um enter, estou dando um enter e eu vou falar inclusive que isso é breaking change. Então eu posso colocar que a breaking change dessa parada é que a other packages won't be able to use this function.

**[01:32]** Ok? Então acabei de botar essa parada e agora eu vou dar um push, legal? Então vou dar um push nessa parada aqui. Prontinho, foi lá pro GitHub. Se eu chegar nas minhas actions eu devo pegar uma action rodando agora aqui. Vai aparecer minha action rodando, eu posso inclusive chegar aqui e ver ela rodando aqui. Passo a passo de tudo que está acontecendo pra mim. Então está setando o ambiente agora pra mim, quando ele for rodar o teste ele não pode passar porque o meu teste não vai achar aquela função. Então deixa ele setar aqui, go run test, vamos aguardar, ele deve estar apanhando aí porque realmente, vamos ver, só que a gente sempre vai depender inclusive esse tempo do próprio GitHub aí pra rodar a aplicação. Às vezes é muito rápido, de forma geral era pra ser rápido aqui, era pra estar já rodando, vamos ver se esse teste não está sendo encontrado ou porque que ele está infinitamente rodando aqui.

**[02:48]** Opa, ele achou um erro, ele colocou aqui undefined soma aqui pra gente, se você perceber. Olha ali, ele saiu, então quer dizer que o meu processo de CI não passou. Então isso que acontece no final das contas, não passou porque ele não achou a minha função soma porque eu mudei o valor. Então isso aqui é importantíssimo pra gente saber quando eu volto aqui no meu code base, eu consigo ver que o meu último commit aqui, ele não passou. Então isso aqui é um ponto importante. Vamos fazer essa parada passar agora? Eu vou chegar aqui no meu teste, vou colocar um soma com letra minúscula agora, vou salvar, vou até rodar um teste local aqui pra ver se ele passou. Passou, agora eu vou adicionar esse cara aqui, vou falar que eu vou dar um fixbug aqui.

**[03:49]** fix test which was not passing with soma function, estou dando um exemplo aqui tá? Function, vou dar um enter, não tem breaking change, nada, estou dando um exemplo aqui pra gente, e agora eu vou dar um push aqui pra mim, maravilha, vou atualizar, você vai ver que está rodando novamente aqui o nosso teste. Vou subir aqui para as nossas actions, tá vendo aqui que tem o nosso fix, opa, eu esqueci do nosso fix, não pegou a minha descrição, elaiá, sem problema, vamos que vamos.

**[04:47]** Agora ele está rodando a parte aqui do meu teste e ele tem que passar nessa parte aqui de gultest. Passou o meu teste, conseguiu rodar a minha função, então quer dizer que a minha aplicação passou. Então agora pela primeira vez você teve a oportunidade de ver o github não permitindo, falando que o meu teste não está passando, então o github actions ele barrou. Nossa Wesley, mas não adiantou nada esse cara barrar, adiantou sim, e você vai entender o porquê no nosso próximo vídeo, quando nós começarmos no final das contas a trabalhar com o pull request, legal? Então olha, inclusive aqui se você ver, tá um checkzinho aqui verde porque passou, então vamos vamos para o nosso próximo vídeo.

**[05:45]** E aí

---

← [Criando primeiro workflow](../m03-iniciando-com-ci/f304-m03-a02-criando-primeiro-workflow.md) · [Ativando status check](../m03-iniciando-com-ci/f304-m03-a04-ativando-status-check.md) →
