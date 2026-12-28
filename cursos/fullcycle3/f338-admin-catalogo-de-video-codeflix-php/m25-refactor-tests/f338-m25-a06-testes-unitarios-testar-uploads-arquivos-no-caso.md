---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Refactor Tests"
aula: 6
titulo: "Testes unitários testar uploads arquivos no caso de uso"
duracao: "06:19"
status: transcrita
conteudo_id: 8721
video_id: "ba4534e3-153b-4eb7-9161-92cc4df5fbb0"
temas: []
---

# Testes unitários testar uploads arquivos no caso de uso

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Refactor Tests](f338-m25-refactor-tests.md)

← [Testes unitários testar upload media do vídeo](../m25-refactor-tests/f338-m25-a05-testes-unitarios-testar-upload-media-do-video.md) · [Testes unitários com data provider para validar upload em massa](../m25-refactor-tests/f338-m25-a07-testes-unitarios-com-data-provider-para-validar.md) →

## Transcrição

**[00:00]** Vamos continuar testando o upload de arquivos e agora a gente pega outros bugzinhos que tem também. Então, a gente já testou aqui o nosso vídeo, viu que tá funcionando, inclusive tá chamando o nosso evento aqui do nosso BASIC, faz o DESPERVE e dispara o evento de domínio, super importante isso. Obviamente depois a gente vai fazer um teste de SPIES pra verificar que realmente chamou esse cara, que realmente chegou nesse ponto, são pontos extremamente importantes, mas perceber que deu certo, o nosso processo tá ok, pelo menos o teste unitário tá ok, depois entra o teste de integração pra ver se realmente tá ok, como elas se comportam integrando. Mas enfim, o que a gente pode fazer agora? Então, testar os outros, testar aqui o upload do BANNER, TAMB, TAMB-ALPHA, inclusive aqui tá com o nome errado, veja, só de olhar aqui nem precisa fazer o teste e já tem bugzinho, então o que eu vou fazer?

**[00:50]** Não vou nem corrigir aqui, vou fazer o teste pra pegar esse bugzinho, simular que a gente não viu, não vi nada, então vamos fazer isso. Então aqui no nosso DTO de entrada, eu vou passar, eu já passei o vídeo, agora eu vou passar também o TAMB, então vou simular que eu tô passando a TAMB, na realidade é o TRAIL, TRAILERFILE, então vamos testar aqui o vídeo e o TRAILER, que são dois arquivos de vídeo, aqui ó, vou dar pra MP4, embora lá tá retornando a extensão de image, aqui no caso a gente tá trabalhando com vídeo, não tem problema não, beleza.

**[01:36]** Então se eu passar o TRAILER, logo o valor não pode ser mais NULL, tem que ser TRAILERFILE, não pode ser NULL, vamos voltar pra ver, já falhou, porque o valor não pode ser NULL e retornou NULL, se você dá um DUMP nesse cara aqui, tá retornando NULL, então agora a gente tem que ir no nosso código e conferir onde que errou, então vamos aqui no nosso TRAILER, cadê o TRAILER, TRAILER, ADD TRAILER, aqui tá ok, aqui eu tô passando o BANNER, no caso eu tenho que passar o TRAILERFILE, TRAILERFILE, veja aqui que eu chamei o método certinho, isso que é importante, pra verificação realmente eu tô adicionando esse cara a nossa entidade, aqui no caso eu tô utilizando o BUILDER, esse vai adicionar isso na entidade, esse BUILDER também tá ok, ADD TRAILER, perfeito, BUILDER tá ok, tá ok, eu nomeio as variáveis, agora sim, vamos ver se ainda tem alguma falhinha, e passou, maravilha, beleza, este aqui é o nosso TRAILER, agora tem outros bugs, nós temos aqui, deixa eu ver o nosso show, TUMB, vamos passar um TUMB, aí temos o TUMB, TUMBHOUSE e o BANNERFILE, vou passar o TUMB, e o TUMB já vai passar um artigo com a extensão .tmg, não importa pra gente a extensão aqui, porque o que interessa é no comportamento, vamos passar no TUMB, logo o RETURN aqui

**[03:19]** não pode ser NULL, o nosso TUMB, ou seja, fez todo o procedimento, no final tem que retornar o TEXT, ctrl alt r e falhou, aí a gente vem aqui no nosso BASING e vamos ver o que tá errado, a gente tá testando agora o nosso TUMBFILE, vem aqui o nosso TUMB, deixa que eu vou passar no BANNER, aqui tem que ser o TUMB, TUMBFILE, mas não tem só este erro, volta aqui de novo, ainda tá falhando, porque aqui, veja que agora é um outro erro, que já é lá onde a gente faz o nosso SAÍDO, então veja que tá lá o nosso objeto de valor, aqui ó, FILEPATH não encontrado, a gente não encontrou este outro bot, FILEPATH, lá no nosso VALUE OBJECT de IMAGE, porque, se eu olhar aqui, esse cara, nosso USER CASE de criação do vídeo, aqui no nosso OUTPUT, aqui, a gente tá retornando, a nossa, a gente utilizou NULL SAFE, bem importante isso, porque pode retornar NULL, é importante, mas, este cara aqui, ele é um VALUE OBJECT, da mesma forma que este também é, só que este aqui é um VALUE OBJECT de VÍDEO, de MÍDIA, e este aqui é um VALUE OBJECT de IMAGE, e lá no nosso VALUE OBJECT de IMAGE, a gente não tem acesso a este outro bot, considerando que ele esteja PÚBLICO, chamado FILEPATH, vamos conferir lá, vamos abrir aqui o nosso IMAGE, observe que este cara, ele é PROTEGIDO, eu poderia colocar ele como PÚBLICO, eu colocando

**[05:00]** ele como PÚBLICO, aí eu conseguiria ter acesso a ele aqui, fazendo FILE, que é o nome que está lá, diferente do outro, que é FILEPATH, este aqui é FILE, isto já resolveria para a gente, mas, a gente já fez, já pensando nisso, um método chamado PATH, que retorna isto para a gente, então, logo aqui, eu posso simplesmente fazer um TEST, simples assim, e como a gente utilizou NULL SAFE, bem importante, este NULL SAFE para não dar erro para a gente, está tudo em paz, vamos ver, a gente já corrigiu aqui todos os bugzinhos, este retorno, logo aqui, passou, e agora, vamos testar os demais, agora qual que eu vou testar, vamos abrir aqui, o ThumbHouse e o BannerFile, ThumbHouse e o BannerFile, perfeito, já conferi que está na nossa BASE, então vou em HINTS, a gente vai lá agora, ThumbHouse, ThumbHouse, perfeito, EdgeThumbHouse, EdgeBanner, Banner, agora acho que está tudo aqui, então roda aqui de novo, e, voilá, passou!

---

← [Testes unitários testar upload media do vídeo](../m25-refactor-tests/f338-m25-a05-testes-unitarios-testar-upload-media-do-video.md) · [Testes unitários com data provider para validar upload em massa](../m25-refactor-tests/f338-m25-a07-testes-unitarios-com-data-provider-para-validar.md) →
