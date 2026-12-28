---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Sequelize"
aula: 3
titulo: "Criando testes para o model de categoria"
duracao: "07:17"
status: transcrita
conteudo_id: 11537
video_id: "86f30d42-6fee-4423-97c2-16f582cf0958"
temas: []
---

# Criando testes para o model de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Sequelize](f344-m07-categoria-sequelize.md)

← [Criando model de Categoria](../m07-categoria-sequelize/f344-m07-a02-criando-model-de-categoria.md) · [Sobre testes de integração e sqlite em memória](../m07-categoria-sequelize/f344-m07-a04-sobre-testes-de-integracao-e-sqlite-em-memoria.md) →

## Transcrição

**[00:00]** Salve, Deus, beleza? Continuando essa saga aqui do nosso CodeFlix, ou seja, vindo do catálogo, nós já temos o módulo de categoria criado ali, inclusive nós até usamos os testes para poder ver se ele está criando certinho e tudo mais, mas agora a gente precisa pensar em testes mais assertivos, testes que de fato vão garantir que aquele módulo está funcionando. No caso do SQLite, como a gente passa o módulo para a instância dele, ele habilita o suporte a banco de dados ali, não tem nem como fazer teste unitário e não tem nem por que fazer, porque a nossa classe basicamente vai ser os campos mais os decorators com todo o mapeamento.

**[00:47]** Então, na verdade, o que a gente precisa fazer é garantir se aquele mapeamento está ok e pelo menos se a gente consegue fazer alguma operação. É o primeiro teste primordial que a gente tem que fazer. Então, vamos dar uma olhadinha aqui de como que isso vai ficar. Eu já trouxe os testes para a gente poder ver juntos aqui na aula. Eu posso ter vários métodos de teste e esses métodos de teste vão poder, às vezes, fazer alguma modificação no banco de dados, fazer ali algum insert. Então, é interessante que a cada teste a gente tenha o nosso banco zerado com todas as tabelas. Então, nós podemos usar aquela estratégia dos hooks do Jest fazendo a criação aqui de uma variável no topo, que é o SQLite, que ela vai ser acessível aqui nos métodos de teste, se a gente quiser fazer alguma coisa.

**[01:43]** Mas antes de cada teste, a gente cria a instância com o SQLite, passando o módulo e faz o sync. Então, a cada teste, nós vamos ter o reset inteiro do banco de dados. Isso deixa ali todo o ambiente para a gente poder fazer o que quiser. E aí, como a variável é disponível ali, eu posso fazer qualquer coisa, apesar de a gente não estar utilizando... Acho que a gente não está utilizando a variável para outras coisas. Mas o primeiro teste que a gente poderia fazer, está aqui já representando, que é muito importante, é garantir se o mapeamento está ok. A gente estava falando na aula passada que a gente olha para cá, aparentemente está ok, mas na hora do teste que você vai pensar, que você vai questionar, para ver se está ok.

**[02:31]** Então, uma vez que eu tenho a instância do meu SQLite criada em cima do meu category model, chega lá internamente ali e habilita o suporte ao banco de dados, eu quero testar o mapeamento. Então, eu consigo pegar os atributos. Vamos ver se os atributos, exatamente o que a gente espera, para ver se não tem nenhum atributo novo. Isso aqui faz, por exemplo, uma coisa que eu gosto nos testes, que é a filada. No momento que eu acrescentar um campo lá no meu módulo e não fizer aqui, não acrescentar no teste, quando eu rodar vai dar erro. Então, ele faz com que você volte no teste, que você questione. Esse comportamento é muito saudável para que você evite problemas na sua aplicação.

**[03:18]** Então, a gente pega todos os atributos. Na verdade, aqui é o mapeamento de todos eles. E aqui, com getAttributes, a gente pega todos. Mas aí, como ele retorna algo mais complexo aqui, vamos até fazer um console.log em attributes e attributes.map para a gente poder ver a diferença entre eles. Então, primeiro a gente tem aqui o problema... Deixa eu colocar um um log em igual a falsa aqui, porque senão é muita coisa que está sendo mostrada na minha tela. E é bom eu colocar em modo watch também.

**[04:10]** Então, nós temos aqui... Eu coloquei os dois consoles.log... É, coloquei os dois consoles.log. Então, a primeira coisa que eu tenho aqui vai ser a minha listinha de atributos. Aqui eu estou usando o ObjectKeys, mas deixa eu passar dessa forma. Que, na verdade, é igual a de cima. Não, não precisa, porque é igual. Então, na verdade, ele retorna um objeto com todos os campos. Então, com o ObjectKeys, eu pego apenas as keys para poder fazer o primeiro teste, que é quais são os campos que estão presentes. Isso aqui é muito importante. Aí a gente já conversou. Aí eu pego cada campo, que ele tem ali o seu devido mapeamento.

**[04:57]** Deixa eu voltar o console.log. Cada campo ele vai ter o tipo, se é chave primária ou se não é, qual que é o nome dele, porque uma coisa é o nome da variável, mas eu posso chegar aqui e falar que o nome dele, se eu não me engano, a informação é o field. Posso falar que lá no banco de dados ele vai chamar xpto. Às vezes, por alguma conveniência, a gente quer fazer uma mudança desse nome. Então, a gente vai pegando aqui o mapeamento, eu quero ver qual é o field, o field name, qual é a chave primária, ou melhor, se ele é chave primária ou se não é, nesse caso, ele tem que ser, e qual é o tipo dele. Para o caso do nome, a gente passa lá o datatype string 255, para a descrição, para a data de criação. Então, isso aqui garante, principalmente no null, não é null e tudo mais. Então, é um teste simples, mas que garante comportamento, vai fazer você voltar aqui se for acrescentado outros campos ou qualquer outra informação que for mudada lá, o teste aqui vai acabar pegando.

**[06:03]** Sempre cria testes para poder fazer essa selada. E a gente cria, pelo menos, um teste de criação. Então, a gente tem o arrange aqui, a gente poderia colocar, não fiz a separação, tem o arrange, o act, e o assert. Então, eu vou criar esse módulo e depois a gente vê ali. Eu poderia até usar o find se eu quisesse aqui também, para poder agregar, a gente tem o category find by primary key. Eu passo ali e consulto. É uma outra forma importante de fazer os testes, porque a gente não pode confiar necessariamente que está ok.

**[06:51]** Às vezes a gente manda lá para o banco de dados, só sendo salvo com outro formato, que a gente não espera. Mas isso aqui já está de bom tamanho, porque depois a gente vai ter o nosso repositório, a gente vai ter mais testes. Então, cada uma das entidades, a gente vai acabar fazendo esse comportamento aqui, para poder fazer o mapeamento. Então, pessoal, vamos continuar a nossa saga. É isso aí, e até a próxima.

---

← [Criando model de Categoria](../m07-categoria-sequelize/f344-m07-a02-criando-model-de-categoria.md) · [Sobre testes de integração e sqlite em memória](../m07-categoria-sequelize/f344-m07-a04-sobre-testes-de-integracao-e-sqlite-em-memoria.md) →
