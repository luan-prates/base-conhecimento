---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Genre - Casos de uso"
aula: 2
titulo: "Sobre saída dos casos de uso de gênero"
duracao: "07:36"
status: transcrita
conteudo_id: 11895
video_id: "9c35c2f0-c397-40af-af32-d4d3c771035e"
temas: []
---

# Sobre saída dos casos de uso de gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Genre - Casos de uso](f344-m17-genre-casos-de-uso.md)

← [Sobre os casos de uso de genre](../m17-genre-casos-de-uso/f344-m17-a01-sobre-os-casos-de-uso-de-genre.md) · [Sobre os inputs dos casos de uso de gênero](../m17-genre-casos-de-uso/f344-m17-a03-sobre-os-inputs-dos-casos-de-uso-de-genero.md) →

## Transcrição

**[00:00]** Salvetas, beleza? Continua a nossa saga aqui no nosso Code Free, faça de mim do catálogo. Nesta aula, eu quero apresentar para vocês aquele output centralizado que normalmente a gente tem feito aqui no curso, porque, como são dados muito pequenos, não tem por que gerar um output específico para cada caso de uso. E, no caso do gênero, tem o relacionamento. Então, para poder deixar bem claro o que eu estava falando na última aula, quando a gente introduziu o capítulo, que, no caso do output de gênero, então, todos os casos de uso, exceto o caso de uso de exclusão, nós vamos ter o id como string, o nome como string, aí vai ter lá as categorias.

**[00:49]** Eu não quero colocar todos os dados. A gente só está simulando aqui, ah, o domain expert, porque a gente precisa pelo menos do nome e a data de criação ali para precisar fazer alguma ordenação. Então, nós podemos criar aqui um outro type, que é o genreCategoryOutput, ou seja, os tipos ali de categoria que o gênero está interessado. Então, a gente vai ter que consolidar isso aqui. Aí tem o isActive, createdAt, e aqui os ids que nós podemos passar ali apenas para poder ficar mais fácil de acessar, ou talvez não passar também. Isso também seria um detalhe. A questão é que no nosso mapeador aqui do output, eu quero receber o gênero, e como segundo parâmetro, a coleção de categorias.

**[01:45]** Para não criar aqui um tipo monstruoso, é bom passar dois parâmetros, porque aí a gente consolida tudo com o entity. E no caso da categoria, aqui o categoriesIds, eu estou até pegando de categorias, mas poderia pegar do próprio gênero também, mas aí a gente pega todos os dados ali, na verdade, todos os dados não, somente os dados necessários utilizando aqui o mape. Então, está aqui o nosso output. Eu tenho aqui também os testes. Eu não quero rodar todos os testes agora. O meu objetivo é que pelo menos no final do capítulo, que as aulas também não vão ser grandes, que a gente tenha todos os testes passando, porque eu desabilitei algumas coisas para a gente poder fazer juntos aqui.

**[02:35]** Então, não estou preocupado por enquanto em rodar os testes. Então, fique atento a essa questão de algum detalhe que a gente tem que modificar, algum detalhe que eu não enviei. Mas é a conversão. A gente acaba criando aqui categoria, não precisa trabalhar com banco de dados, é realmente um teste unitário. Por isso que o Tester Builder ajuda demais. E aí tem ali a conversão, verifico se ele está convertendo bonitinho, conforme tem que ser. Vou pegar o caso de uso de criação, apesar que a gente não vai trabalhar nele nessa aula. Então, nós vamos ter todos os casos de uso retornando dessa forma. O de listagem vai ser diferente.

**[03:23]** Nós vamos acabar tendo aqui as categorias do gênero. Depois a gente dá uma olhada nessa lógica, que é uma lógica um pouco mais complexa, porque eu tenho que pegar as categorias do gênero e passar para cada Output no Items e formular. Cada gênero ser realizadinho bonitinho, com as suas devidas categorias, mas a gente acaba utilizando aqui também. Mas eu queria apontar um cenário que vai ser inerente aqui nos casos de uso, como o de criação e de update. A gente vai acabar tendo que acessar o repositório de categoria, nesse caso de uso, além do repositório de gênero, para poder consolidar as categorias.

**[04:17]** Isso é normal. Se eu preciso fazer uma consolidação, a gente acessa múltiplos repositórios. Pode ser que a gente tenha, às vezes, não só uma aplicação, mas um caso de uso que se torna mais complexo. Então, se você às vezes acessa vários repositórios, para poder consolidar a sua saída, isso pode representar um problema de performance, porque a gente teria que fazer várias consultas. Por isso que a gente está falando pode. Tem que tomar cuidado com preocupação excessiva de performance que, às vezes, é apenas neuro que você tem.

**[05:04]** Mas pode fazer várias consultas, sendo que se eu fizesse uma consulta no banco, seria muito melhor. Estou acessando menos banco de dados, estou sendo mais eficiente. Então, nesses casos de uso que eu acabo consolidando, fazendo escrita, estou criando um pedido, criando gênero, criando categoria, a gente poderia trabalhar com o CQS. Cuidado para não confundir com o CQRS. O CQRS acaba sendo o Command Carry Segregation. E acaba sendo um Design Pattern que todo método que faz uma alteração de dados, ele não retorna nada.

**[05:55]** Para fazer com que eu queira consultar alguma coisa, eu uso o método de consulta. Então, eu separo consulta e escrita, isso a gente está falando em nível de programação. Então, eu posso aplicar esse conceito no meu caso de uso, permitindo assim, vou criar um gênero ou atualizar um gênero. Então, o meu Output vai apenas retornar o ID. No caso do Update, nem precisaria retornar o ID, porque o ID eu já estou passando como parâmetro, então precisaria retornar nada. Então, esses casos de uso, eles só se preocupariam em escrever os dados, e não seriam afetados por essa necessidade de consulta. Fazendo com que quem está usando lá a nossa camada exterior, o Controller, ele vai usar, então, dois casos de uso.

**[06:48]** O primeiro para poder fazer regras de negócio, e um caso de uso qualquer que vai fazer a consulta. Então, todas essas refatorações de consulta ficam segregadas nos casos de uso de consulta, não afetando os casos de uso que fazem escrita. Fazendo com que o nosso código fique mais estável. Então, esse é um modelo que não é a verdade do universo, o que a gente tem que deixar claro, mas que em uma situação que você possa ter muito impacto, muita mudança, acaba afetando esses casos de uso de escrita. Então, usar o CQS acaba sendo interessante. Então, pessoal, feito aqui essa questão do Output, na próxima aula a gente vai começar a olhar para o nosso caso de uso de criação.

**[07:34]** Então, é isso aí e até a próxima.

---

← [Sobre os casos de uso de genre](../m17-genre-casos-de-uso/f344-m17-a01-sobre-os-casos-de-uso-de-genre.md) · [Sobre os inputs dos casos de uso de gênero](../m17-genre-casos-de-uso/f344-m17-a03-sobre-os-inputs-dos-casos-de-uso-de-genero.md) →
