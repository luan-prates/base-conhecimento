---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Infra"
aula: 7
titulo: "Implementar o método findone do repositório de categoria"
duracao: "06:05"
status: transcrita
conteudo_id: 11148
video_id: "99246b97-db3e-425d-9583-568238847fe4"
temas: []
---

# Implementar o método findone do repositório de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Infra](f339-m09-infra.md)

← [Converter dados do elasticsearch para um array de entidades](../m09-infra/f339-m09-a06-converter-dados-do-elasticsearch-para-um-array-de.md) · [Criar uma exception personalizada no projeto entitynotfound](../m09-infra/f339-m09-a08-criar-uma-exception-personalizada-no-projeto.md) →

## Transcrição

**[00:00]** Então agora a gente vai implementar o nosso método findone do repositório. Beleza, então vamos ver o que a gente tem aqui. A gente está fazendo o nosso método para encontrar justamente pelo ID e isso daqui está funcionando. Porém, na lógica que a gente tem hoje, se eu encontro o registro, beleza, eu estou simplesmente usando o DDD. E se eu não encontro? Então isso aqui pode dar problema. Então o que a gente vai fazer? Primeiramente eu vou considerar que vai encontrar e retorno a entidade e depois a gente simula o segundo caso. Então aqui eu vou dar um return createEntity para criar a nossa entidade, passando os dados para criar a entidade. Aí se você quiser ter certeza do que está retornando aqui, a gente pode vir aqui no nosso findone, no nosso método e aqui eu dou simplesmente um ddResponse.

**[00:56]** Enquanto isso eu vou parar de deixar. Enfim, eu venho aqui. Beleza, está aqui. Trouxe o único registro. Então agora eu tenho que pegar ele que está dentro de hits. Hits. Dentro de search. Mesmo caso, after. Então vamos pegar essa informação. Vem aqui. Vou pegar o que está dentro de hits. Hits. Nós temos o nosso first. Dentro de first nós temos o nosso after. Atualizo. Opa, não encontrou o source. Deixa eu voltar aqui. Deixar hits. Vamos ver como é que está aqui.

**[01:45]** Estamos dentro de hits. Source. Ah, o zero é o primeiro registro. Source. Beleza. Pego na primeira posição. E agora eu pego o source. E aqui eu pego o nosso after. Maravilha. Então nós já temos aqui um array com os dados que eu preciso. Então agora eu pego esse array que eu tenho aqui. E chamo o nosso createEntity. Passando um array com os dados. Atualizo aqui. Opa, dei um erro aqui. Deixe eu ver onde está o erro. Acho que ele criou a entidade certinha. Deixa eu jogar isso aqui.

**[02:37]** Uma variável chamada entity. Vou só dar um debug nessa variável. Olha, está criando bonitinho. Beleza. Está tudo certo. Como eu estou retornando um objeto. Ele já não está conseguindo converter esse objeto para objeto de iso. Acredito que seja isso. Por enquanto vou só usar um dd. Passa um dd e acabou o problema. Passa um dd aqui. E aqui eu deixo ele retornar normal. E a nossa implementação está certinha. Tudo certo. Ok.

**[03:22]** E se agora eu passo um id errado. Vamos passar aqui só para simularmos o erro. Passando um id errado. Está tomando certo. Ah, porque ele conseguiu procurar pela correspondência. Então ele é inteligente para isso. Não precisa colocar a correspondência igual no banco de dados. Vou colocar agora um valor que realmente não existe. Que não dá nem match com isso. Ele é inteligente para fazer um match. Não precisa colocar exatamente igual. Bem legal. Agora sim. Deu o erro que eu queria chegar.

**[04:07]** Não encontrou esse cara na posição 0. Ele retornou hits. Mas esse cara aqui não retornou porque é vazio. Então o que a gente pode fazer? Eu vou instalar um exception. Uma exception personalizada. Quando não encontrei esse cara aqui. Vou dar um ctrl-x nisso. Vou criar uma variável data para receber isso. Se existe isso, beleza. Caso contrário. Data recebe NULL. Então nosso data vai ter o valor com array com os dados que ele retornou do Elasticsearch. Ou vai ter NULL.

**[04:52]** Então como ele tem NULL, eu posso ter um if dentro. Se esse valor for igual a NULL, ou seja, não data. Aqui por enquanto vou instalar um exception. Exception. Perfeito. Então se encontrou, eu faço o return. Caso não encontrou, dá um erro. Então eu vou instalar o nosso exception.

**[05:37]** Perfeito. É exatamente isso que eu preciso. Eu podia falar que ente com id não foi encontrado. Maravilhoso isso daqui. E é isso que eu preciso. Porque se eu agora passo um valor correto. Repare para minha entidade bonitinha. Exatamente como precisa ser. Se não encontrou, eu estouro uma exception. Perfeito.

---

← [Converter dados do elasticsearch para um array de entidades](../m09-infra/f339-m09-a06-converter-dados-do-elasticsearch-para-um-array-de.md) · [Criar uma exception personalizada no projeto entitynotfound](../m09-infra/f339-m09-a08-criar-uma-exception-personalizada-no-projeto.md) →
