---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "API Rest de Categoria"
aula: 11
titulo: "Iniciando testes de integração do controller de categoria"
duracao: "09:57"
status: transcrita
conteudo_id: 11733
video_id: "4ae75626-5009-4ee9-9eea-5cfa75ffe75a"
temas: []
---

# Iniciando testes de integração do controller de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [API Rest de Categoria](f344-m11-api-rest-de-categoria.md)

← [Testes de unidade no controller de categoria](../m11-api-rest-de-categoria/f344-m11-a10-testes-de-unidade-no-controller-de-categoria.md) · [Criando fixture para categoria](../m11-api-rest-de-categoria/f344-m11-a12-criando-fixture-para-categoria.md) →

## Transcrição

**[00:00]** Salve, Deus. Beleza? Continuando essa saga aqui no nosso Code Suite, só estou diminuindo o catálogo. Agora que a gente já tem ali os testes de unidade, eles estão funcionando, a gente viu ali que delimita-se os mocs, os dados de entrada, os dados de saída, consolida a operação e depois faz as verificações e verifica-se se os mocs de fato foram chamados com os métodos pertinentes. Agora a gente vai testar a integração. Então, agora a gente já está chegando no topo da pirâmide antes dos testes end-to-end, porque esse teste de integração do controller já vai avaliar uma série de camadas da nossa aplicação, porque agora ele vai avaliar o controller, o caso de uso, o repository, banco de dados, enfim.

**[00:49]** A gente está avaliando várias coisas. Mas, no final das contas, esse teste de integração vai acabar sendo o que a gente já fez aqui. Nós vamos delimitar um dado de entrada para o método do controller, ele vai chamar o caso de uso, repassando essa informação, vai ser executada a regra de negócio, o repositório vai executar o que tem que ser e a gente vai avaliar a saída disso para ver se foi armazenado lá só algum caso de uso de consulta, para ver se ele está consultando um dado pertinente. Então, bora começar a trabalhar aqui com o nosso teste. Eu vou acabar fazendo aqui uma mudança no categories mod, para não ficar dois testes soltos ali e a gente começar a confundir, eu vou pegar o teste de unidade dele, eu vou mover aqui para a pasta testes, vocês já estão carecas de saber essa organização que a gente está usando aqui, e eu vou criar o categories.controller.int.spec.ts.

**[01:52]** Outro detalhe também sobre os testes de integração, na aula anterior eu falei sobre a importância de testes de unidade em controller, mas eu não estou aqui para poder falar que você é obrigado a fazer testes de unidade, às vezes você pode não querer fazer, eu acho válido, só acho que testes de unidade agregam muito valor e você já descobre muitos comportamentos, muitos bugs simples e não custa nada, mas se você não quiser também, às vezes eu não faço testes de unidade em alguns controllers, algumas coisas nesse sentido. Então, vamos criar aqui um DescribeCategoriesController, o Copilot já está sabendo aqui da ideia.

**[02:42]** Como a gente vai acessar sempre os métodos do controller, então tem que ter um CategoriesController e sempre também a gente vai usar o repositório para poder avaliar o comportamento, então aqui eu não me importa exatamente qual o tipo desse repositório, eu sei que ele tem que ser lá do nosso iCategoryRepository. Aqui agora no BeforeEaching, nós vamos ter aquele código para poder... Estou fazendo um teste de integração, nós vamos gerar um módulo para poder carregar esse controller com todo o container de serviços somente para parte desse módulo. Então, eu quero criar aqui uma variável que eu vou chamar de módulo, que vai ser daquele tipo de TestingModule, que vai ser igual a teste do módulo de teste do Nest, CreateTestingModule.

**[03:39]** Beleza. Então, aqui nos importes, nós vamos pegar o ConfigModule, o nosso, cuidado para não pegar o do Nest, forRoot, depois o DatabaseModule, que vai montar lá o SQLite com o SQLite, e o CategoriesModule. E aqui eu já vou fazer um compile direto, porque o compile é o que vai ativar essa questão aqui da promessa, e eu não importei o CategoriesModule. Aí eu preciso fechar essa partezinha daqui. Então, eu já quero pegar o controlador, a gente faz ali o módulo get, e quero pegar o repositório também.

**[04:28]** Então, o módulo. E aqui a gente registrou ele com o CategoryRepository, e é por isso que trabalhar com aqueles objetos que a gente organizou os providers fica bem melhor, porque aí não gera confusão. Aqui eu vou fazer assim, eu estou pegando um IRepository, mas aqui a gente acessa. CategoryProviders.Repositories.CategoryRepository.Provide, que é o nome, fica grande assim, mas a gente não vai errar. Então, nós temos as duas variáveis, estou falando que não estão sendo usadas. Aí quais vão ser os testes? A gente vai testar ali se está criando, se está consultando, fazer aquele CRUD completo, mas um teste antes disso é muito importante.

**[05:20]** Eu quero ver se ele está de fato definido, quero o teste que a gente já tinha feito antes, mas agora a gente vai ter mais coisa nesse teste. Então, a gente vai ter aqui a avaliação. Primeira coisa, o controller está definido? Tá, mas aí eu vou pegar cada serviço que está dentro desse controller, então eu vou pegar controller, createUseCase, eu quero ver se ele é igual à instância do createCategoryUseCase. Eu já expliquei da importância desse teste aqui, porque às vezes o container de serviços pode estar com algum problema, alguma coisa que você fez, e aí isso aqui vai ser nu. Então, logo aqui de cara, antes de fazer qualquer coisa, a gente já vê se o serviço está ali.

**[06:07]** Se não estiver, ele já vai dar um erro logo de cara. Então, a gente vai fazendo isso para os outros também. Então, expect, controller, vou pegar o próximo que vai ser o update, ele tem que ser da instância do updateUseCase. Será que eu queria que o compiler já fizesse para mim aqui? Tá, eu tenho esse código aqui, deixa eu copiar ele. Inclusive, o teste já deu certo. A gente avalia os outros também. Maravilha. Ele vai executar tudo ali, então agora eu tenho 141 testes com 29 switches.

**[06:59]** Isso aqui, a princípio, pode parecer bobo, mas mais para frente, pode ser que na hora que a gente tornar essa aplicação um pouco mais complexa, a gente passe por um erro desse tipo. Isso aqui é muito comum, você vai registrando providers e alguma coisa que você fez errado ali em relação às dependências dos providers, o Nest não consegue resolver, mas também não dá um erro, e aí quando você vai fazer o teste, tudo isso aqui, ou algum deles, fica como nu e você não vai conseguir usar aquele serviço ali dentro do seu próprio controler. Então, isso aqui já valida logo de cara, evita da gente tentar ficar executando as outras operações de forma desnecessária, tá? Então, agora, daqui para baixo, é o que a gente já sabe, a gente vai ver, precisa criar uma categoria.

**[07:51]** A gente vai criar uma categoria, aí a gente vai fazer aqui a passagem dos dados e as avaliações, no final das contas, com o controller. A gente precisa fazer a atualização da categoria e fazer as avaliações. Eu não quero repetir esse tipo de teste aqui, por dois motivos. Primeiro, porque a gente já viu esse tipo de teste no curso. Acho que não precisa passar de novo. E segundo, porque os testes que a gente vai ficar fazendo aqui para poder avaliar a entrada e a saída, vão ser muito próximos do end-to-end.

**[08:41]** Com a diferença que no end-to-end, a gente vai levantar o NestJS inteiro e vai formular uma resposta, e vai formular uma requisição HTTP, mas no final das contas, a chamada para os métodos do controller vão ser bem parecidas. Então, por que não a gente aproveitar essa simulação do que eu quero ter como input e como saída, tanto para o teste de integração do controller, quanto para o teste end-to-end. E aí que vai entrar um conceito que eu vou abordar aqui na próxima aula, que vão ser as fixtures que vão nos ajudar com isso. Então, a gente vai colocar ali até mesmo erros de validação que já vão estar tudo pronto, nossos testes vão ficar bem menores, e a gente vai reusando no teste de integração do controller e no end-to-end.

**[09:37]** Então, à medida que você vai refatorando o seu software, vai adicionando coisas, fica mais fácil para poder manter, porque você vai lá e muda as fixtures, já vai acabar incidindo tanto no teste de integração do controller e no end-to-end também. Então, vamos evoluindo a nossa saga. É isso aí, e até a próxima.

---

← [Testes de unidade no controller de categoria](../m11-api-rest-de-categoria/f344-m11-a10-testes-de-unidade-no-controller-de-categoria.md) · [Criando fixture para categoria](../m11-api-rest-de-categoria/f344-m11-a12-criando-fixture-para-categoria.md) →
