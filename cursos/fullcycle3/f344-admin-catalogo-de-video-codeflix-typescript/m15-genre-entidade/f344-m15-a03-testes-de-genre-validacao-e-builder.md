---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Genre - Entidade"
aula: 3
titulo: "Testes de Genre validação e builder"
duracao: "06:32"
status: transcrita
conteudo_id: 11888
video_id: "a7099aed-7945-4b49-9834-81f761b62b13"
temas: []
---

# Testes de Genre validação e builder

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Genre - Entidade](f344-m15-genre-entidade.md)

← [Criando entidade Genre](../m15-genre-entidade/f344-m15-a02-criando-entidade-genre.md) · [Criando contrato de repositório de Genre](../m16-genre-repositorio/f344-m16-a01-criando-contrato-de-repositorio-de-genre.md) →

## Transcrição

**[00:00]** Salve, Dez, beleza? Continuamos a nossa aula aqui no CodeFlix, nossa admin do catálogo. Agora, vamos ver nessa aula a validação do gênero, os testes dele também. A gente vai manipular um pouquinho o agregado, a entidade, para ver o funcionamento dela. E o TestDataBuilder, que é idêntico ao que a gente já fez com a categoria, exceto pela questão do relacionamento. Então, bora aqui para o VS Code. É até bom que fica aqui o Git para mostrar o que tem de diferente. Então, nós temos o TestDataBuilder que está importado aqui na entidade e a Factory do Validator. Quando se faz a criação, se faz a validação de todos os campos. Quando tem um change name, faz a validação do nome.

**[00:47]** E aí, tem o método de validação, que é igual ao de categoria, e o método do Faker. Essa aqui é a modificação. Já na validação, como eu falei, não tem diferença nenhuma. A gente não vai se importar com a validação desses IDs aqui. A nossa entidade não vai validar banco de dados. Quem vai validar isso aqui é a camada de aplicação. Já deixo aqui o aviso, depois a gente repete novamente, que fica bem claro. Eu já falei que a gente poderia ter uma validação, se isso aqui seria uma instância do Category, mas a gente está confiando no nosso domínio, porque toda a entrada dos casos de uso e tudo mais estão sempre validadas.

**[01:34]** Então, você pode acrescentar, pode até acrescentar uma validação para objetos de valores aqui também com o próprio Class Validator. Não vejo problema em fazer isso. Beleza. Então, vamos dar uma olhadinha aqui no TestDataBuilder. A diferença em relação à categoria, nós vamos ter aqui um PropAlfactory, que vai ser uma coleção. Então, olha só, a gente não está lidando aqui com um Map. Depois, na hora de fazer o Build dela, lá embaixo que nós vamos gerar o Map. Aí a diferença vai ser em relação aos métodos. Ao invés da gente usar o método if, que é para poder setar, colocar a informação, nós vamos ter o AddCategory.

**[02:23]** Então, aí eu vou fazendo um push e depois a gente vai consolidar lá embaixo. Quando eu gero um gênero aqui, quando eu estou gerando um gênero, eu não estou pensando no número de categorias que eu tenho que lidar. Mas a gente quer sempre fazer aquela situação de ter um gênero.fakeBuild. Melhor, quero gerar um gênero e quero fazer o Build dele. Então, isso aqui vai acabar colocando pelo menos um CategoryId na nossa coleção para a gente já ter alguma coisa. Então, a ideia é a gente sempre manter esse Build gerando ali de forma completa o que a gente precisa.

**[03:13]** Então, olha só o que está acontecendo aqui no Build. Eu gero um CategoryId e vejo quantos eu tenho na variável lá de cima. Ah, eu tenho alguma coisa nela, então a gente faz lá aquele call factor que é chamado para todo mundo para poder fazer as funçõezinhas lá passando o índex e a gente vai ter alguma lógica. Caso contrário, ele vai ter uma só. Aí, tendo aqui uma ou várias e tudo mais, a gente está passando o map aqui para o create. E depois eu estou chamando o validate aqui só para poder forçar mesmo a validação e o restante é igual. Todos os meus dois testes estão passando, que são os que eu criei.

**[04:03]** Então, vamos dar uma olhadinha em relação ao agregado aqui de gênero. É quando eu for testar o construtor. Então, olha só. Eu quero passar aqui somente as informações obrigatórias, que é o nome e o CategoryId. Então, aqui eu gero um mapa que eu estou passando o construtor. Aqui eu até passei o genérico, eu posso passar no map, mas na verdade aqui eu acho que ele vai chear porque eu tenho que mandar para o... para tudo para a mesma linha, mas eu não preciso necessariamente porque ele vai ter inferência de tipo aqui. Acho que aqui na variável ele até não colocou, mas vai ter inferência, não deu nenhum errinho ali. Então, o map a gente já viu que se cria, eu passo ali um array, cada posição chave-valor.

**[04:50]** Cada posição chave-valor. E a gente testa as propriedades. Então, estou testando ali se o CategoryId é igual ao meu map aqui de cima. Estou usando o toWequal nesse caso, é uma das formas de a gente fazer esse teste de objetos mais complexos. Em relação ao GenUid, não tem nada. Na criação aqui também é a mesma coisa, eu posso até reduzir, estou só mostrando maneiras diferentes que eu posso trabalhar. Aqui é o caso de adicionar as categorias. Então, eu faço um Add do meu objeto de valor. Aí eu olho, o meu CategoryId é igual ao meu CategoryId, aí eu olho, é bom de trabalhar com o map porque a gente já tem um monte de informações.

**[05:37]** Consegui fazer o delete, o set a gente já viu, posso pegar somente as keys, posso pegar os valores, o size me retorna o total. Se eu estou adicionando, quero ver se o total é igual a 1. Aí eu quero ver se o que está lá dentro é igual um mapa que eu estou passando aqui. E estou utilizando sempre o Validate que está com o mock aqui em cima, que é essa primeira parte, a gente está fazendo a mesma coisa de categoria, sempre mockando. E aí tem a parte do Notification que a gente faz a validação do 255. Então, não tem nenhuma diferença do que a gente já viu em relação à categoria a não ser um map, que é uma estrutura que não é complicada de manipular.

**[06:22]** A gente vai agradecer depois de como ela já está facilitando a nossa vida. Então, pessoal, vamos continuar a nossa saga. É isso aí e até a próxima.

---

← [Criando entidade Genre](../m15-genre-entidade/f344-m15-a02-criando-entidade-genre.md) · [Criando contrato de repositório de Genre](../m16-genre-repositorio/f344-m16-a01-criando-contrato-de-repositorio-de-genre.md) →
