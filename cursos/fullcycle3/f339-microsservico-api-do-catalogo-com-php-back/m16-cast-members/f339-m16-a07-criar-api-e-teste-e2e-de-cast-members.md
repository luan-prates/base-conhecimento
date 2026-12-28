---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Cast members"
aula: 7
titulo: "Criar api e teste e2e de cast members"
duracao: "06:20"
status: transcrita
conteudo_id: 11446
video_id: "6a1068ac-26c5-4845-8b42-c50dfe174383"
temas: []
---

# Criar api e teste e2e de cast members

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Cast members](f339-m16-cast-members.md)

← [Teste de integração de cast member](../m16-cast-members/f339-m16-a06-teste-de-integracao-de-cast-member.md) · [Criar graphql e teste e2e de cast members](../m16-cast-members/f339-m16-a08-criar-graphql-e-teste-e2e-de-cast-members.md) →

## Transcrição

**[00:00]** Então agora a gente vai criar a nossa API e também vamos criar o nosso teste de end-to-end para a API. A gente já tem tudo isso pronto, os nossos outros módulos obviamente a gente vai aproveitar isso para ser mais produtivo porque isso também já foi muito bem masterizado em módulos anteriores. Com feito esse disclaimer, bora continuar. Nós temos aqui nossas APIs, vou pegar aqui do Django, tanto faz. Encontro o Shift-S do nosso teste, vou renomear ele aqui para CastMember, beleza? Vamos trabalhar ele aqui. Onde tiver General, a gente coloca CastMember, onde tiver General, tá certo.

**[00:55]** CastMember, API, ListAllCastMembers. A gente põe disso mesmo. Certo, ok. A gente espera 10 registros, vamos esperar que atorne para mim o ID, o Name e o Type. Eu create that, perfeito. Esse segundo caso aqui, eu tenho que passar um ID válido, porque lembrando que ele bate no Elasticsearch, isso é bem importante. Então, a gente tem aqui o nosso Dump, nosso Dump dos CastMembers. Posso pegar qualquer registro aqui. Vou pegar esse último, vou copiar essa linha, aí fica mais fácil a gente fazer esse teste. Coloco aqui, pego esse ID, porque esse ID que é importado lá para o Elasticsearch.

**[01:44]** Perfeito. Então, aqui a gente pega o ID, o Name e o Type. E aqui os valores, o ID é exatamente esse, eu devolvo o mesmo ID. Marquei. O Name, eu espero que seja este nome aqui, MrVendor. Perfeito. A gente tem o nosso Type. O Type, eu espero, a gente tem um tipo aqui no final, 2. Um tipo desse cara que tem que ser 2.

**[02:30]** Beleza. Coloco essa linha aqui. E vamos para o próximo. Aqui eu coloco o NotFound, se a gente passar um Fake ID, retorna o NotFound. Perfeito. O teste já está aqui. Eu vou obviamente rodar isso aqui. Vai falhar e tem que falhar mesmo, porque esses valores não existem. Esse Endpoint nem existe também. Então, vamos criar o nosso Endpoint, Controller e etc. Então, o nosso Controller fica dentro de App, dentro de HTTP, Controllers e API. Vamos pegar aqui de Genre ou de Size. Esse cara tem o nome de Cast Member, API Controller. E aqui onde estiver, vamos controlar, onde estiver Genre, a gente coloca Cast Member.

**[03:24]** Certo? E vamos dar uma conferida. Os Outputs aqui estão ok. Os Use Cases também estão ok. Esses Resources ainda não existem. Então, a gente tem que ir a eles. Eu posso dar um Test aqui, que fica mais fácil. Paste. CtS. Esse cara tem o nome de Cast Member Resource. Perfeito. Então, a gente retorna o ID, o Name e o IP. Maravilha. Ok, já está ok.

**[04:09]** Então, o nosso Controller está criado. Bem simples, né? Esse modelo, esse capítulo é realmente extremamente simples. Só a gente na rota aqui e já declara essas rotas. Aqui, eu vou jogar para cima, agora para baixo. Onde estiver Genres, coloca Cast Member. E o nosso Controller é o Cast Member API Controller. Cortei ele aqui. Cortou bonitinho. E bora testar a nossa brincadeira. Vamos ver se a nossa API funcionou. Será que funciona de primeira? Pus os dedos e olha, falhou. Legal? Vamos falhar também, porque a gente vê o que está de errado. Vamos conferir aqui por alto. Vamos conseguir identificar nenhum erro.

**[04:54]** Deixa eu ver o que ele me falou. Ah, já sei. Faltou o nosso Bind. Por quê? Porque lá no nosso Use Case, vou pegar aqui o nosso Cast Member. Bind. Pegar o Bind, Cast Member. Faz qualquer um dos Use Cases aqui. Veja que a gente está injetando essa interface. Faltou fazer o Bind. Quando a gente vai injetar nessa interface, na realidade não injeta a interface, mas sim o repositório que realmente implementou essa interface. Então, o que a gente tem que fazer? Vamos entrar no nosso App Service Provider. E aqui a gente faz o nosso Bind. Viu aqui? Vou escrever aqui embaixo.

**[05:45]** Onde injetou o nosso Cast Member Repositor Interface. A gente vai colocar o nosso Cast Member Repositor. Corta a escala. Beleza. Fez o Bind agora. Roda esse teste aqui de novo. E passou. Maravilha, olha só. Quase de primeiro. Rodou todos os nossos testes. E a nossa API está funcionando perfeitamente. É isso aí e bora continuar.

---

← [Teste de integração de cast member](../m16-cast-members/f339-m16-a06-teste-de-integracao-de-cast-member.md) · [Criar graphql e teste e2e de cast members](../m16-cast-members/f339-m16-a08-criar-graphql-e-teste-e2e-de-cast-members.md) →
