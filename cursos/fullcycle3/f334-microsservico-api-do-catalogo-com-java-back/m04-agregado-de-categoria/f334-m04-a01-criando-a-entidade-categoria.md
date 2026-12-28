---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Agregado de Categoria"
aula: 1
titulo: "Criando a entidade categoria"
duracao: "05:00"
status: transcrita
conteudo_id: 10888
video_id: "de69cbde-d5fa-430b-a6d0-81272f5051fb"
temas: []
---

# Criando a entidade categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Agregado de Categoria](f334-m04-agregado-de-categoria.md)

← [Atualizando o projeto base](../m03-scaffolding-do-projeto/f334-m03-a02-atualizando-o-projeto-base.md) · [Adicionando validações na categoria](../m04-agregado-de-categoria/f334-m04-a02-adicionando-validacoes-na-categoria.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e bem-vindos a mais uma sessão. Estamos começando aqui a sessão de agregado de categoria. Ela é uma sessão, como vocês podem ver, que está mais enxuta. A gente já vai trazer tanto a parte de Domain, a nossa entidade de categoria, quanto a parte dos Use Cases. A gente já vai trazer tudo aqui nessa única sessão, porque nesse microserviço a gente não vai estar trabalhando mais tanto com o DDD e com o CRUD, igual a gente teve no Admin. Aqui é mais enxuto. Ele é um query model do Admin. A gente vai trabalhar aqui com a exposição dos dados. Então, essa parte de Domain mesmo é mais fraco. Ele é mais replicação do dado e disponibilização através do LastSearch, GraphQL, etc. Por isso que essa parte de Domain é um pouquinho mais enxuto. Então, bora lá. O que a gente tem aqui? A gente tem as exceptions que a gente já tinha deixado e o dummy. O que a gente vai fazer? Eu vou dar um Alt-Insert aqui e vou Package Category. Beleza. Agora, na caruda mesmo, sem vergonha de dizer, eu estou com o nosso outro querido projeto aqui, que é o projeto do Admin. Eu vou até deixar ele numa aba lateral aqui, meio de lado mesmo, de propósito, para vocês saberem quando eu estou num e quando eu estou no outro. Então, vamos aqui no Admin e o que a gente vai fazer é trazer algumas entidades mesmo, copiar a entidade e trazer. Então, a gente vai fazer

**[01:43]** isso com a categoria. Vou trazer aqui a entidade de categoria, porque justamente ela já está bem pronta para aquilo que a gente quer. A gente não precisa ficar recriando. A única diferença, como eu já dei uma parinha pra vocês, é que a gente não vai estar trabalhando com DVD aqui. Aqui a gente vai trabalhar com a replicação, a parte mais enxuta e mais prática do dado. Então, vamos lá. Vamos fazer uma limpa. Eu apaguei aquela parte de aggregate root e a gente vai trazer aqui o id. Como esse cara não tem muita regra em cima, a gente pode até trabalhar com essa parte de domain sendo imutável. Inclusive, até dá pra trabalhar com esse cara sendo um record class, porque daí ele fica mais enxuto, mas não tem problema. Vamos deixar assim mesmo com a imutabilidade convencional, igual a gente conhece com o nosso querido private final. Então, esse cara aqui, sendo string anId, aqui a gente tem o disId igual a anId. Aqui tem até uma validaçãozinha, cannot be null, cannot be null. Vamos tirar isso aqui, zero validação aqui. Aqui também, vamos tirar essa parte aqui. Beleza, então a gente tem o nosso construtor privado, new category, vala, não vamos precisar. Aqui é string, beleza. Aqui, aeCategory, beleza.

**[03:24]** Vamos tirar aqui o validate por hora, depois a gente vem e implementa ele. Activate, deactivate, update, getter, setter, clone, tudo vala. Vamos colocar aqui, vamos importar getter, vamos selecionar o getter pra tudo, o getter que tem que ter. Só um detalhe, vou mostrar pra vocês. Getter, aqui você consegue falar o estilo do template, então lg padrão, que daí fica getId, getName ou recordStyle, que fica mais enxuto. A gente vai usar o recordStyle, seleciona tudo, enter, beleza. Aqui é id, recordStyle, name, description, aqui na verdade é só active, created, updated e o deleted. Beleza, estamos com a nossa entidade pronta. Simples assim galera, estamos prontos aqui. Esses created, updated e deleted yet, nem faz sentido.

**[04:27]** Na verdade, o deleted yet, principalmente, não faz muito sentido, mas ok. Vamos deixar aqui, pra gente ter um outro tipo de classe que vai ser serializado e deserializado, como uma classe de data. Acho que é legal pra aprendizado. Bom, é isso, na próxima aula a gente vai trazer as validações, os testes etc. Então, estamos com a categoria aqui, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Atualizando o projeto base](../m03-scaffolding-do-projeto/f334-m03-a02-atualizando-o-projeto-base.md) · [Adicionando validações na categoria](../m04-agregado-de-categoria/f334-m04-a02-adicionando-validacoes-na-categoria.md) →
