---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Cast members"
aula: 1
titulo: "Criar os tests unit entidade de cast members"
duracao: "06:32"
status: transcrita
conteudo_id: 11440
video_id: "8fc15cf1-11fd-42bb-b670-09961bd7ec37"
temas: []
---

# Criar os tests unit entidade de cast members

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Cast members](f339-m16-cast-members.md)

← [Criando o graphql e testes e2e de genre](../m15-genre/f339-m15-a16-criando-o-graphql-e-testes-e2e-de-genre.md) · [Criar a entidade de cast members](../m16-cast-members/f339-m16-a02-criar-a-entidade-de-cast-members.md) →

## Transcrição

**[00:00]** Então, agora nós vamos, na prática, criar o nosso módulo, o nosso capítulo de Cast Member. Esse é o mais fácil de todos, sem dúvidas, porque é o que menos tem exigências, é o que menos tem características mais diferentes. O próximo é um pouco mais complexo, mas esse aqui em si é bem fácil. Então novamente eu deixo aqui a sugestão que você faça esse módulo aqui à parte, você tente fazer, mas obviamente tem que ir às aulas de apoio para servir como referência. Não estou dizendo para você não assistir às aulas, longe disso. Mas para que você se desafie, caso não tenha se desafiado até o momento, e consiga andar com suas próprias pernas a partir de agora. Então, essa é a minha sugestão. Enfim, então feitos e sabendo, o que a gente vai fazer? Vamos começar aqui pelo nosso teste.

**[00:45]** Obviamente a gente vai aproveitar tudo aquilo que a gente já tem pronto, já que são módulos de leitura, então é bem fácil. Então vamos aqui dentro de unit, criar o nosso teste unitário, primeiramente, para o nosso módulo. Vou copiar aqui tudo que está dentro de categoria, aliás, vamos fazer pouco a pouco, né? Vamos colocar o nosso new folder, neste caso para castmember, só para não ficar tanta coisa para fazer difícil copiar. Dentro de castmember a gente tem o nosso domain, nosso folder de domain, dentro de domain nós temos nossas entities, as entidades de castmember, e lá dentro eu vou copiar esse cara aqui. Vou copiar isso daqui, colo aqui, oi 71, opa, copiei errado, eu removei tudo isso aqui que eu acabei, eu volto aqui e copio apenas o nosso teste, o domínio, este, vou copiar aqui, venho aqui e compasso, perfeito.

**[01:59]** Tiramos esse arquivo, coloco o nome dele fazendo castmember, tanto faz, eu estou copiando aqui no caso de categoria, que é o mais simples, pois desse, mas eu poderia copiar esse aqui também do de general, o general também daria certo. Aqui eu vou dar um replace, onde tiver categória, vou dar um ctrl-h, a gente vai colocar castmember, que é o nome da nossa entidade, ainda não existe, castmember, depois de definir as propriedades dela, mas basicamente aqui vai ter, vai ter o id, ok, já vamos trabalhar nesse teste primeiramente. Vou dar um replace nos demais itens aqui, onde tiver categoria, eu vou colocar castmember, não tiver categorias, não tem, beleza, então o que ele vai ter, tem um id, tem um nome, não, não tem nome, tem um nome sim, desculpa, tem um id que é do tipo id, o nome, não tem description, e ele tem um cara chamado type, que é o tipo do castmember, do membro do elenco, que basicamente vai ser um enum, que vai ser ator ou diretor.

**[03:10]** Então a gente tem, vou lhe dar o nome, aqui a gente tem o type, não tem esse executive, esse type aqui, ele precisa ser uma instância, por enquanto eu achei ele como no, não no, mas basicamente ele precisa ser uma instância de um enum, a gente vê isso, no date time, enfim, com as coisas que a gente tem aqui, enfim, vamos lá criar nossa entidade agora só pra gente trabalhar, porque se eu criei aqui agora, ele vai dar um erro, porque a gente não definiu nenhum enum, então fica bem difícil trabalhar aqui, porque a gente vai passar um tipo, e esse tipo é do tipo castmember type, e quem é esse cara aqui?

**[03:55]** Esse castmember type, basicamente ele vai ser um enum, um enum do tipo int, então a gente vai definir o namespace desse cara, como ele é um enum especifico desse nosso recurso, então ele vai ficar dentro de core, dentro de castmember, dentro de domain, enums, e aqui vai ter o nosso castmember type, beleza, a gente definiu aqui o nosso enum, e um tipo que ele precisa ter, não precisa um teste para enum especifico, não acho essa necessidade assim, os propriedades que precisa, o id, o name, o type e o createAt, só isso e nada mais estou validando o nome, o type, é que eu posso lá, aquilo tem que ser uma instância off, to be instance off, castmember type, perfeito, estou validando aquela instância disso, o resto está ok, nesse segundo teste a gente faz aqui, estou criando agora, passando o nome, passando a description, não precisa passar esse executivo, acho que nem precisa testar esse outro caso aqui, posso testar só, por exemplo, nesse segundo caso, onde eu vou sim passar a data, e eu vou passar o type também, só que com um tipo diferente, eu consigo validar o valor também, um type nesse segundo caso, eu vou querer levar como um tipo diretor, e aí eu vou conseguir garantir os dois tipos que eu preciso, se não tiver obviamente dá um erro, beleza, não precisa validar esse executivo, em description, novamente

**[05:44]** está no valido, aqui no valido, o tipo, novamente, para verificar se é permanente, posso verificar depois o valor também, parece que a gente já está validando os tipos, beleza, então esse teste aqui está feito, então agora o nosso próximo papel, basicamente, é criar esse carinha, ou seja, criar nossa entidade, se eu rodar esse teste aqui, vai falhar, e tem que falhar mesmo, assim eu espero, falhou, muito bom, e agora então é criar nossa entidade para atender justamente esse teste aqui, especificamente esse nosso teste aqui, é isso aí, e bora para a nossa próxima aula.

---

← [Criando o graphql e testes e2e de genre](../m15-genre/f339-m15-a16-criando-o-graphql-e-testes-e2e-de-genre.md) · [Criar a entidade de cast members](../m16-cast-members/f339-m16-a02-criar-a-entidade-de-cast-members.md) →
