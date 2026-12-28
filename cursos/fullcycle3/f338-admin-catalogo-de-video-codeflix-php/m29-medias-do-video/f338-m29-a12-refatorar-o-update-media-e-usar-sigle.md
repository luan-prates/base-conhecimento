---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Medias do vídeo"
aula: 12
titulo: "Refatorar o update media e usar sigle responsability principle"
duracao: "06:32"
status: transcrita
conteudo_id: 8918
video_id: "3d61339b-6a7e-41e5-8701-0a2c8631ecf4"
temas: []
---

# Refatorar o update media e usar sigle responsability principle

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Medias do vídeo](f338-m29-medias-do-video.md)

← [Teste de integração e validar que banner realmente foi atualizado](../m29-medias-do-video/f338-m29-a11-teste-de-integracao-e-validar-que-banner.md) · [Teste integração atualizar a media do video](../m29-medias-do-video/f338-m29-a13-teste-integracao-atualizar-a-media-do-video.md) →

## Transcrição

**[00:00]** O que que é interessante a gente fazer agora? Sempre pensar também nos princípios do SOLID, trabalhar com, por exemplo, o princípio da responsabilidade única, que na verdade é o mais fácil da gente entender. Perceba que este nosso método aqui, o nosso UpdateMedia, ele está fazendo muitas coisas. Isso aqui, ok, não tem como você escapulir de encontrar a entidade no banco, que foi persistida no banco, mas veja que aqui a gente está fazendo um processo de atualização do trailer, de atualização do banner, e depois vai ter a atualização do próprio vídeo, vai ter a atualização também do Thumb, ThumbHalf e por aí vai. Então veja que este método aqui vai ficando bem grande. O que que a gente pode fazer? Subdividir ele em vários. Eu posso, por exemplo, criar outros métodos aqui para fazer isso, mas o que que eu prefiro fazer neste caso aqui, que acho que faz mais sentido, aí é questão de critério, de escolha mesmo.

**[00:48]** Eu vou criar um Attrace para ficar mais organizado. Vou criar um Attrace dentro de Eloquent, e aqui dentro eu vou criar um Attrace chamado VideoTrace, para deixar tudo relacionado ao nosso Eloquent de vídeo, ou seja, o nosso repositório de vídeo. Deixa eu definir o namespace dela, tudo certinho. Colocar o namespace, vai estar dentro de App, Repositories, Eloquent, dentro de Trace, certo? O nome dela vai ser CreateVideoTrace, que é um nome bem simples mesmo, e eu vou trazer essa responsabilidade para cá, dessas UpdatesMedia para cá. Então eu vou criar o primeiro aqui chamado, por exemplo, PublicFunctionUpdateMedia, e no caso eu vou atualizar, por exemplo, a mídia vídeo.

**[01:47]** Então eu vou ter um também que vai atualizar, o retorno vai ser Void, é bem claro que não retorna nada. O segundo vai atualizar a mídia trailer, que é o que a gente implementou, retorna Void, beleza? E só para a gente começar a melhorar isto aqui, eu vou pegar este mesmo if, tudo aqui, e joga para o nosso Trace, para este método aqui. Então aqui eu preciso saber a entidade, EntityCoin que eu vou atualizar, eu preciso saber também o Model, que é o que eu estou chamando EntityDB, eu vou rechamá-lo de Model, o próprio objeto do Model, porque se eu não passo esse objeto Model, eu tenho que repetir este if aqui em todos, ou seja, essa consulta em todos, então estaria tendo mais gargalo para o banco.

**[02:40]** Então eu vou saber que o Model, vou definir o Model, vai ser do tipo Model, aqui em EntityDB eu vou chamar de Model, importar as mídias types, beleza? Vou importar aqui a nossa Entity, vou importar a Entity correta, Model, beleza? Só para identificar que é um objeto do Model, tudo certo, e este aqui que eu já falei dele, é este cara aqui, só para parar de dar if, a gente pode fazer também, deixa eu ver se vai dar certo. Vou pegar o vídeo e nomeá-lo para Entity, agora consegue interpretar, então resolveu outro, não um problema, mas um outro warning.

**[03:35]** E aqui agora, o que a gente faz, eu faço um disso, Update, tem que utilizar o Trade, deixa eu utilizar o Trade, deixa eu dar um use, nosso Trade, vídeo Trade, volto para cá, agora eu chamo nosso Update, MediaTrailer, nele eu passo primeiramente a entidade, aqui é, primeiramente a entidade, e, segundamente, a sequência, nosso EntityDB, que é o Model, que é o objeto do Model. Vamos rodar o teste aqui, ver se não quebrou nada, perfeito, só que eu vou rodar todos os testes aqui, Ctrl-Alt-F, vou rodar todos os testes aqui e ver se não quebrou nada, e o mesmo agora, eu vou pegar essa lógica daqui, traga ela para o nosso vídeo Trade, e eu vou criar um método para fazer isso, então veja, eu tomo um método para fazer cada coisa.

**[04:42]** Eu vou chamar ele, por exemplo, mais ou menos o nome que eu coloquei ali, Update, agora Image, no caso, Banner, retorno void, trago essa lógica para cá, aqui no meu também vai receber a nossa Entity, o Model, aqui onde estiver o EntityDB eu coloco Model, importo o nosso ImageTypes, perfeito, resolvido, e aqui agora, o que a gente faz?

**[05:35]** É bem mais simples, eu passo um Dis, Update, Image, Banner, e passo a Entity, e o Objeto Model, que é o nosso EntityDB, vou deixar o nome mais real mesmo, não é EntityDB, é ObjectModel, utiliza, vou rodar aqui o teste novo, e a gente vai passando, só para desencargo de consenso, vou dar um Ctrl-Alt-F, rodar todos os testes do arquivo, e agora vou dar um Ctrl-Alt-L para rodar todos os testes, e tem bastante testes, isso aí, e passou todos os nossos testes, 521 acertações, muito bom.

---

← [Teste de integração e validar que banner realmente foi atualizado](../m29-medias-do-video/f338-m29-a11-teste-de-integracao-e-validar-que-banner.md) · [Teste integração atualizar a media do video](../m29-medias-do-video/f338-m29-a13-teste-integracao-atualizar-a-media-do-video.md) →
