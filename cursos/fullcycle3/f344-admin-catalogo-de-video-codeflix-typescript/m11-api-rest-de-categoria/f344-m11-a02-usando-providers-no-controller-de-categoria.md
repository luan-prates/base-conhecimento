---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "API Rest de Categoria"
aula: 2
titulo: "Usando providers no controller de Categoria"
duracao: "05:53"
status: transcrita
conteudo_id: 11724
video_id: "487449fa-79e7-4475-bab1-465d9abfd234"
temas: []
---

# Usando providers no controller de Categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [API Rest de Categoria](f344-m11-api-rest-de-categoria.md)

← [Melhorando registros de providers](../m11-api-rest-de-categoria/f344-m11-a01-melhorando-registros-de-providers.md) · [Criando a operação de criar categoria](../m11-api-rest-de-categoria/f344-m11-a03-criando-a-operacao-de-criar-categoria.md) →

## Transcrição

**[00:00]** Salve dados, beleza? Continuando essa saga aqui no nosso Codefix, ou seja, vindo do catálogo. Agora vamos pensar, e na verdade não só pensar, mas implementar, o acesso do Categories Controller aos casos de uso, porque a gente só está interessado ali aos casos de uso, a gente não vai acessar o repositório diretamente, para poder fazer as operações em torno da categoria. Isso pode parecer linear, se a gente quer pegar tudo ali no Controller, mas existe também outros modos da gente trabalhar. Então, bora ver isso aqui no VSCode. A princípio, aqui no Nest, a gente poderia fazer da seguinte forma. A gente quer os casos de uso, então para cada caso de uso a gente poderia colocar, tipo, Create Use Case, ou Category Create Use Case, algum nome relacionado dessa forma, e aqui eu passo o Create Category Use Case.

**[01:02]** Só de fazer isso aqui, o Nest vai saber injetar exatamente, tem que tomar cuidado que não é sempre assim, porque nós estamos registrando o caso de uso com o próprio nome da classe. Então, aqui pelo Reflect Metadata, o Reflect Metadata do JavaScript, ele consegue saber que tem que ser injetado aqui. Então, eu poderia ir colocando vírgula os outros casos de uso. Isso é o que normalmente se faz no Nest. Você tem várias dependências, vai colocando aqui. Mas, eu não gosto de trabalhar dessa forma quando a gente começa a ter várias dependências, porque principalmente para testes de unidade, toda vez que você vai fazer um New Categories Controller, você vai ter que passar aqui 5 casos de uso e isso torna muito complicado. Eu acho que não é produtivo. Então, nós temos uma outra forma de lidar com a injeção da dependência aqui, que é ela sendo direto numa variável. Isso que eu estou passando aqui, tem tudo na documentação do Nest. Então, eu posso fazer assim, Create Use Case, que é do tipo, Create Category Use Case, mas essa variável aqui, o Nest não sabe que a gente quer injetar um serviço ali. Então, eu sou obrigado a colocar um Inject, e dentro desse Inject, provavelmente você já viu em alguma aplicação Nest,

**[02:43]** sabe justamente para poder forçar que o Nest faça a injeção. Aqui eu passo o Create Use Case. Ou, eu poderia fazer, se eu quisesse também, a chamada daquele CategoryProviders.UseCase.CreateCategoryUseCase .Provide, tá? Se eu quiser fazer dessa forma aqui também, gerando um nome maior, eu posso. Eu prefiro usar o nome da classe, que a gente já sabe que está registrado o nome da classe. Mas, esse caminho todo aqui, vai acabar caindo aqui. Isso aqui a gente vai deixar mais para testes e outros modos. Então, a gente vai passar exatamente aqui a referência da própria classe. Então, deixa eu copiar aqui, para a gente poder adiantar, que são algumas linhas. A gente vai ter esse cenário aqui.

**[03:35]** Então, eu vou importar o Use Case de Update, o de Exclusão, o de pegar uma categoria e o de listar várias categorias. Isso aqui é legal, porque eu não preciso nem ter construtor. Posso submetê-lo daqui. E em testes que eu precise trabalhar aqui com o meu controller, eu posso fazer um new e depois eu escolho. Ah, eu posso chegar ali, então. Tenho aqui o meu controller, né? Eu posso chegar aqui e fazer na função Creators e Case, que ele está como privado, a gente faz assim para poder mudar a dependência. Eu posso passar um mock aqui, eu posso passar alguma outra coisa. Então, é apenas um estilo de que eu gosto.

**[04:27]** Aí, o construtor, ainda eu posso passar coisas nesse construtor, se eu quiser. Então, tira daqui. E agora, então, nós temos já os casos de uso para poderem ser usados. Todos estão registrados justamente com o devido nome da classe. Esse inject também funciona no controller, porque às vezes a gente tem um serviço, vou dar um exemplo. Eu tenho aqui um Service1, que na verdade ele está registrado sobre um nome que é uma string ou que é uma interface. E eu não tenho como passar aqui um tipo que vai fazer o nest e injetar isso aqui direto. Então, quando eu tenho não uma classe como a referência de registro do serviço ali no container, serviços do nest, a gente tem que vir lá com o arroba inject. Por isso que às vezes você tem que usar. Às vezes tem uma lib que se integra com o nest, ela faz assim, ah, um inject model, um inject repository, porque o registro ali não é linear, então você precisa usar o decorator como forma de decorar aquela variável ali para mostrar para o nest como que ele tem que fazer essa injeção. Maravilha pessoal, então com isso aqui registrado, agora nós vamos trabalhar dentro do controller. Vamos seguir nossa saga, é isso aí e até a próxima.

---

← [Melhorando registros de providers](../m11-api-rest-de-categoria/f344-m11-a01-melhorando-registros-de-providers.md) · [Criando a operação de criar categoria](../m11-api-rest-de-categoria/f344-m11-a03-criando-a-operacao-de-criar-categoria.md) →
