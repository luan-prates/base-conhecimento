---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Test data builder"
aula: 3
titulo: "Criando testes para o test data builder"
duracao: "07:04"
status: transcrita
conteudo_id: 11533
video_id: "b8f4f267-28d3-4e9f-97b3-8eb5d8bbf9cf"
temas: []
---

# Criando testes para o test data builder

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Test data builder](f344-m06-categoria-test-data-builder.md)

← [Criando test data builder para Categoria](../m06-categoria-test-data-builder/f344-m06-a02-criando-test-data-builder-para-categoria.md) · [Utilizando test data builder no teste do repositório em memória de categoria](../m06-categoria-test-data-builder/f344-m06-a04-utilizando-test-data-builder-no-teste-do.md) →

## Transcrição

**[00:00]** Salve, Deus, beleza? Continua a salsagem aqui no nosso CodeFlix, nosso admin do catálogo. Então, agora com o Tester Builder na mão, nós vamos entender um pouco mais sobre ele, vendo os testes. Então, eu já trouxe aqui os testes dele, a gente vai vendo aqui os testes que foram feitos. Inclusive, uma coisa que eu não fiz na aula passada, que é instalar o Change.js, senão a gente não vai conseguir rodar os nossos testes. Então, bora lá pra nossa IDE. A primeira coisa que eu vou fazer aqui, então, é fazer um npm install change alibi. Tem o typescript separado, então a gente vai ter que fazer o arroba typeschange aqui, e eu vou colocar menos menos seis e menos dev, que são dependências para desenvolvimento.

**[00:55]** Então, ele tem que sumir esse errinho daqui. Pronto, sumiu o errinho. Então, está aqui o nosso teste, eu coloquei ele no mesmo nível aqui da entidade também. Então, nesse caso, seria interessante que a gente começasse, vamos pegar aqui o caso do Tester Builder, discutir sobre questões de teste também. A gente tem as propriedades, então, antes de testar qualquer coisa, seria interessante testar, ir testando cada propriedade, e depois a gente vai lá e testa o build para poder consolidar. Essa seria a etapa recomendada aqui, testar pelo build logo de cara, faz com que a gente despreze o comportamento de cada especificidade da granularidade aqui do nosso Tester Builder. Então, a primeira coisa é eu vou testar o meu Category ID, beleza. Então, a gente usa lá o Category Fake Builder, aí eu posso usar aqui o A Category, sempre quando eu quiser lidar com a informação diretamente, chamei ela de Faker. Então, eu posso chamar aqui Faker.Name, Faker.Qualquer outra coisa que ele vai gerar de forma aleatória, mas o Category ID, ele é undefined. Então, não posso gerar ele de forma aleatória, porque esse método aqui, o GetValue, para o Category ID Created Yet, ele vai lançar esse errinho aqui na hora que eu fizer a chamada, por conta que a gente colocou que são os campos opcionais, que a gente não precisa necessariamente passar, porque vão ser gerados ali dentro da própria entidade. Então, esse aqui é um método para a gente poder ver se um erro foi lançado quando eu chamei o Faker Category ID. Ele vai ter que falar ali que a propriedade não tem uma factor, eu preciso

**[02:38]** pelo menos uma vez chamar ali o If e o UUID para que ele tenha um valor. Então, o If e o UUID passando qualquer coisa. Eu preciso ver também se ele é undefined, isso é importante para poder definir o comportamento, isso aqui também documenta. E aí vem a chamada com o UUID. Então, se eu passar um UUID para ele fixo, será que eu vou ter, a gente está usando aqui também o Fluent Pattern, todo o método If vai retornar um This, para a gente poder fazer sempre ponto, ponto, ponto, ponto, para ir colocando as informações. Então, será que é a instância do próprio Category Fake Builder? Eu quero ver se o que eu tiver lá dentro da minha variável, que é privada, é o valor que eu passei. E se eu quiser trabalhar com uma Factory? Chamei a Factory, é o valor? Beleza, então é isso que a gente vai fazendo para todos os campos. E tem também o caso do Index, quando a gente passa aqui essa Factory, a gente está passando agora uma Factory com o Mock, será que ela está sendo chamada? Na verdade aqui eu nem testei com o Index, o nome eu acabei testando provavelmente aqui. Para o nome, a gente passa aqui uma função, e aqui no momento que eu fizer o Build, eu quero ver se tem um teste zero, que a gente está usando o

**[04:18]** Index aqui. Inclusive, esse nome desse teste, eu coloquei com o Index aqui, a gente nem está testando isso. Vou colocar assim, Factory 2, ou até vou fazer o seguinte, depois eu coloco aqui, melhorar o nome. Melhorar este nome. Fica bem melhor. Então, a gente tem esse mesmo teste, esses mesmos testes para o nome. No caso do nome, como ele vai ser uma função? Ah, então eu quero ver se ele é uma função logo de cara, depois eu quero ver se ele está chamando lá o Chance Word, que aqui também a gente está usando o Mock em cima da Lib. Eu estou passando diretamente para o Faker a instância que eu estou espiando o método Word, eu quero ver se ele foi chamado. Só para poder garantir, quando eu fizer lá um Faker Build, o Word vai ter que ser chamado pelo menos uma vez. Aqui para a descrição está sendo chamado o parágrafo. Esses testes ficam disponíveis para vocês poderem dar uma olhada. O que a gente tem de diferente aqui, mais abaixo, é em relação a criação.

**[05:47]** Então, eu quero fazer aqui agora o Build, e aí eu avalio cada propriedade. Category ID, eu tenho que ver se é uma instância de UUID. Eu não sei qual é, eu só quero ver se me interessa se é uma instância de UUID. O nome, como ele é gerado de forma aleatória, então eu quero ver se ele é uma instância de String, a descrição também é a mesma coisa, o Exactive sempre é True, e se tem uma data. Agora, e se eu passar os valores, aqui a gente vê como o Test Data Builder é usado. Tem ali o UUID, o IfName, o IfDescription, está desativado, então o Exactive tem que ser False. Agora eu quero criar vários, então eu posso passar aqui o TheCategories com vários, e aí eu uso ali, no caso, um ForEach para poder fazer a mesma avaliação. Então, aqui a gente vai ver um pouquinho do uso desse cara, e a gente vai vendo também durante as aulas.

**[06:41]** Sinta-se à vontade de, se quiser, acrescentar outros comportamentos aqui, Test Data Builder é o que eu falei, não tem uma coisa necessariamente taxada, não existe um padrão, você vai criar Builder Pattern, e vai adequar, vai colocar os métodos conforme a sua necessidade. Então, vamos evoluir na nossa saga, é isso aí, e até a próxima!

---

← [Criando test data builder para Categoria](../m06-categoria-test-data-builder/f344-m06-a02-criando-test-data-builder-para-categoria.md) · [Utilizando test data builder no teste do repositório em memória de categoria](../m06-categoria-test-data-builder/f344-m06-a04-utilizando-test-data-builder-no-teste-do.md) →
