---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Finalizando casos de uso do video"
aula: 2
titulo: "Criar o caso de uso para atualizar um vídeo"
duracao: "05:18"
status: transcrita
conteudo_id: 8731
video_id: "87ecd057-2c76-4663-8060-0c8545af309c"
temas: []
---

# Criar o caso de uso para atualizar um vídeo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Finalizando casos de uso do video](f338-m26-finalizando-casos-de-uso-do-video.md)

← [Criar o teste unitário de update de vídeo](../m26-finalizando-casos-de-uso-do-video/f338-m26-a01-criar-o-teste-unitario-de-update-de-video.md) · [Melhorar o builder no basevideousecase](../m26-finalizando-casos-de-uso-do-video/f338-m26-a03-melhorar-o-builder-no-basevideousecase.md) →

## Transcrição

**[00:00]** Ok, a gente já tem o nosso teste unitário para a edição de um vídeo e agora é criar justamente o nosso use case, não só o use case, mas tudo que a gente pré-determinou aqui, como por exemplo, o próprio use case, vou usar o namespace, os GTOs e outras coisinhas. Então vamos começar aqui pelo nosso use case, então vamos criar primeiramente este use case, o nosso update, deixa eu separar onde ficou este cara, eu joguei tudo dentro disso aqui, o teste está ok, eu deixei os testes jogados aqui dentro, mas não tem problema não, está tranquilo. Agora, a implementação em si, está ficando dentro de source, dentro de core, use case, aí dentro de vídeo, a gente está separando aqui bonitinho, então vamos criar um diretório chamado update e tudo que é relacionado a parte de update fica aqui dentro, fica mais organizado assim. Aqui dentro eu vou criar o nosso update use case, saíra aqui, bonitinho, aí tem os GTOs, deixa eu definir já o namespace deste cara, qual que é o namespace? O namespace é core, use case, caso vídeo, update, beleza. O nome da class, exatamente a class está aqui no nosso unit test, ela vai estender o nosso base, lembrando que se ela não estender o base aqui, ela já vai dar indiretamente erros, por que? Não vai dar erro porque no nosso base, eu não forcei o tipo, saíra

**[01:40]** aqui no nosso base, no nosso use case, eu não forcei o tipo, eu falei que teria que ser um tipo do base, aí eu poderia até criar um teste unitário aqui, ou obrigar a criar um teste unitário neste nosso carinha aqui, para a gente verificar se ele realmente está estendendo do nosso base e unit test, mas de qualquer forma também vai dar certo, porque a gente já tem ali no próprio, a criação deste use case aqui, que faz o teste mesmo, ele já valida o construtor, então de certa forma está ok, tudo tranquilo em relação a isso, base, vídeo, vou estender este cara, base, vídeo, use case, deixa eu ver por que ele não está importando, ou não está importando o nosso base, deixa eu ver por que, vou pegar o nome e space dele, auto extend, e não vai mesmo, aí tem alguns pontos também que no nosso base a gente vai precisar mudar, porque, perceba, que aqui ó, a gente tem dois builders diferentes, foi a estratégia que nós traçamos, para o nosso de create, nós temos este builder de full, que poderia ser chamado de create builder video, ficaria mais interessante, mais direto, com um nome mais coerente, e para o nosso update, nós vamos utilizar outro builder, então logo, eu injetar este aqui no construtor, marra este aqui no construtor e não dá certo, isto daqui já não atende mais, tem que investigar um tipo bem fixo aqui, este aqui está errado, não que esteja errado, mas assim, como a

**[03:23]** gente está trabalhando com a dinâmica onde eu quero reaproveitar os itens, eu tenho que mudar isso, depois eu me preocupo com isso, eu só finalizo aqui o nosso update, então o update está ok, vamos definir agora a assinatura dos demais, o que mais eu vou precisar aqui, de class, o que está faltando, nós temos o nosso GTO de entrada e saída, que já está com o nome e space bonitinho aqui, vamos criar aqui o GTO, então aqui dentro de update, vou então criar o nosso diretório GTO, deixa eu ver se ficou com maiúsculo ou minúsculo, estou com o maiúsculo, perfeito, e qual que é o nome do GTO de entrada, é o UpdateInputVideoGTO, perfeito, vamos criar aqui o nosso GTO, vou passar o namespace dele, e o namespace vai ser UpdateGTO, não precisa usar nada, não precisa estender nada, e o nome vai ser justamente este, e depois aqui a gente muda o construtor, coloca nas propriedades de entrada, ou seja, o que é que eu preciso servir para editar um vídeo, vou dar um CTRL SHIFT S e salvar esse cara aqui com o nome de Update, agora Output, perfeito, então o GTO também está ok, que era o propósito, então a gente já criou o nosso UpdateVideoUseCase, criamos o nosso GTO de entrada e saída, e deixa eu ver se faltou alguma coisinha, está ok,

**[05:10]** e perfeito, então sim, as classes estão criadas, a partir de agora a gente começa a implementação, então é isso aí, e bora para as nossas próximas aulas.

---

← [Criar o teste unitário de update de vídeo](../m26-finalizando-casos-de-uso-do-video/f338-m26-a01-criar-o-teste-unitario-de-update-de-video.md) · [Melhorar o builder no basevideousecase](../m26-finalizando-casos-de-uso-do-video/f338-m26-a03-melhorar-o-builder-no-basevideousecase.md) →
