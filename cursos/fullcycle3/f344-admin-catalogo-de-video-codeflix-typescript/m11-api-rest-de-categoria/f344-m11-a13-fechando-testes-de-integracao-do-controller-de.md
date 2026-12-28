---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "API Rest de Categoria"
aula: 13
titulo: "Fechando testes de integração do controller de categoria"
duracao: "21:39"
status: transcrita
conteudo_id: 11753
video_id: "12c99c53-a43d-480f-a617-d6b377b3633a"
temas: []
---

# Fechando testes de integração do controller de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [API Rest de Categoria](f344-m11-api-rest-de-categoria.md)

← [Criando fixture para categoria](../m11-api-rest-de-categoria/f344-m11-a12-criando-fixture-para-categoria.md) · [Rodando API em dev e ativando env de dev](../m11-api-rest-de-categoria/f344-m11-a14-rodando-api-em-dev-e-ativando-env-de-dev.md) →

## Transcrição

**[00:00]** Salve, Daz, beleza? Continuamos essa saga aqui no nosso CodeFix, nosso admin do catálogo. Agora que nós já temos ali a feature, já está disponível para vocês aí no código-fonte, vai ficar bem mais clara agora a utilização disso ali nos testes de integração. Então, bora criar esses testes de integração. Como nós temos vários cenários e a gente quer performance nisso, nós estamos utilizando aqui ainda no teste de integração o SQLite Memory, é interessante que isso aqui vire um teste IT, então, eu vou colocar um describe. Nós vamos ter o teste .IT com os dados. Então, os dados de entrada a gente já tem.

**[00:47]** Então, eu vou colocar aqui, arrange createCategoryPicture.arrangeForCreate. E o bom também é que esses dados vão estar fortemente tipados. Então, a gente pode colocar assim, quando o boreIsAndData, que é o que a gente tem aqui, como essa variável está dentro do objeto, ela é acessível diretamente dessa forma. Então, agora eu passo a minha função assíncrona e a gente vai receber aqui o expected e o sendData.

**[01:33]** O copilot já matou a charada aqui. Então, qual que é a primeira coisa que eu tenho que fazer aqui? Na verdade, eu estava pensando na atualização, não tem que cadastrar dado nenhum. Eu vou chamar o meu controller.create, passando os meus dados de entrada. Aqui eu não estou validando. Essa validação que a gente colocou aqui no outro método, que nós temos a validação aqui da request, ela vai entrar lá no teste. A gente não tem como olhar isso aqui agora para o controller, como eu estava explicando na última aula. Category.controller.

**[02:21]** A gente não consegue fazer a validação nesse teste de integração porque não tem a ação, a não ser que a gente forçasse, mas aí não tem necessidade aqui. Passo os dados direto e a gente vai testar assim. Então, ele vai devolver o quê? Ele vai devolver o presenter. Aí, a gente vai fazer agora uma avaliação disso aqui. Uma vez que ele devolveu o presenter, eu posso verificar... Será que ele coloca em uma outra ordem aqui, mas tanto faz. Eu quero verificar se o meu presenter é igual a a gente fazer um newCategory.presenter passando o output do nosso caso de uso.

**[03:14]** Como que eu consigo pegar esse output? Eu consigo pegar o category.output.mapper passando a minha entidade. Então, eu consigo passar para poder fazer... Vai ser a mesma coisa que eu verifico se o presenter que saiu daqui vai ser igual o que a gente está formando. E, aqui, eu não tenho a entidade, eu posso consultar essa entidade utilizando o quê? O repositório. Então, faço um findById passando aqui um newUUID.presenter.id. Isso aqui a gente já viu um teste logo de cara batendo lá no banco de dados.

**[04:01]** Então, aqui, pegamos a entidade, beleza. Esse aqui é o primeiro teste que a gente pode fazer. Deixa eu ver se eu não comi nenhuma bola em relação a alguma coisa aqui. Tem um expected que a gente não usou ainda e ele está chiando por conta de quê? Será que está faltando? Eu acho que está sobrando, né? Estava sobrando um aqui. A minha extensão do VS Code já deu certo, mas vamos rodar aqui o TestWatch. Olha como que fica cada testezinho. Ele vai ficar com o SendData sendo serializado.

**[04:48]** Como não é um objeto complexo, ele vai conseguir serializar tudo. Agora, cuidado, que isso aqui deve ser sempre o mesmo dado para você poder, por Jest, falar que o teste ainda não foi testado. Porque se você vai usando aquele TestDataBuilder, você poderia gerar uma outra descrição, um outro nome, aí ele colocaria que botou um teste que não foi executado. Então, observe que aqui eu estou fixando o nome e estou fixando também a descrição, justamente para a gente não ter esse tipo de comportamento. Mas eu preciso testar aqui também o que vem na entidade, é legal, é importante.

**[05:35]** Então, eu posso pegar aqui a entidade .toJSON para até ficar fácil. Usamos o toStrictEqual. Aqui eu tenho que tomar cuidado, porque na hora que eu estiver fazendo a avaliação aqui, o toJSON vai colocar um CategoryId aqui, eu não posso passar diretamente o Presenter. Então, eu vou falar que CategoryId vai ser igual ao Presenter.id. O CreateDirect também eu vou passar para cá. E o restante é o que eu espero. Então, os dois é que eu preciso marcar dessa forma. Beleza.

**[06:21]** Aí ele show aqui com alguma coisa. O expected não é... Espera aí, eu errei alguma coisa aqui. Aqui é expect. Coloquei força do hábito, agora deu certo. Então, eu tenho mais um teste que foi concluído aqui. Olha que legal isso, porque o meu teste fica muito simples. O que é complexo é a minha entrada de dados que está separada num outro arquivo. Então, fica muito mais fácil para eu poder manter o teste. Essa separação nesse nível aqui é muito importante. Então, a gente vai ter o mesmo cenário. Aí, eu vou pegar aqui o meu Arrange. Vou usar o que ele já fez aqui, mas aí eu tenho a minha fixture para atualização.

**[07:09]** Aqui é Arrange for Update. Beleza. Antes de qualquer coisa, a gente precisa fazer um teste. Antes de qualquer coisa, a gente precisa criar a categoria antes de fazer a atualização, senão vai dar uma zica na hora de fazer a atualização lá. Então, nesse caso aqui, eu não criei... Ou melhor, acho que eu criei uma categoria aqui, mas tanto faz. A categoria é criada aqui para poder consolidar os dados de atualização. Eu tenho que criar uma categoria aqui antes. Então, eu posso fazer aqui a geração do Category com a fixture category.fake.aCategoryBuild.

**[08:07]** Não importou aqui a categoria, pronto. Eu só tenho acesso ao repositório quando estiver ali já com o Jest rodando. Então, eu só posso fazer o repositório em Search. Dentro do beforeEach, que vai ser executado aqui antes do meu teste. Então, aqui vai ser um pouco semelhante, porém, aqui eu vou ter o Update, que eu vou passar o ID da minha categoria. Então, aqui vai ser category.id para poder pegar somente a string e o sendData que eu recebo lá da minha fixture. Tá.

**[08:53]** Então, aqui eu consulto a minha entidade. A gente vai fazer a avaliação dos dados. Vamos fazer aqui a... Somente essa parte que ele está dando o erro aqui para ver se ela vai passar. Olha só. Agora, a gente vai acompanhando as modificações. Então, é o mesmo sistema. O que resta aqui para a gente poder fechar é justamente esse toJson aqui. Eu tenho que tomar o devido cuidado. Eu acho que ele vai dar alguma diferença. Por que ele não atualizou? Ou deu tudo certo? Acho que deu.

**[09:42]** Ele estava dando o erro antes. Maravilha. Aqui seria bom... Eu vou até copiar esse código aqui. Eu tenho que tomar o devido cuidado na hora que eu for criando certas variações. Eu prefiro usar esse código aqui porque ele vai avaliar se a gente quer acerir aquele valor, se a gente quer testar aquele valor ou não. Vamos pegar aqui o caso da... Inclusive, eu até lembrei de remover aqui o código. Vamos ver aqui essa description. Eu não estou passando a descrição para atualizar. Então, ela deve permanecer a mesma que está antes.

**[10:27]** Aquele anything ali seria se eu quisesse não... Falar para o Jest não olhar ele. Mas é melhor a gente não passar porque aí o que vai acontecer aqui? Inclusive, aqui eu preciso até melhorar essa lógica porque, às vezes, eu estou passando a descrição como null undefined. Na verdade, eu quero ver se a description está presente em expected. Aí eu vou usar o valor que está lá, seja ele uma string ou nulo undefined. Caso contrário, eu pego o valor que vai ser preservado. E aí nós precisamos também fazer uma mudança aqui. Porque, dado que o nosso input...

**[11:16]** Apesar que aqui no nosso teste de integração não que a gente está passando o objeto. Que eu posso não... Não sou obrigado a passar todas as informações. A gente poderia, inclusive, até tirar essa interrogação se a gente quisesse. Aí forçaria que a gente teria que passar o updateCategoryInput aqui. Não poderia passar um objeto puro, como está aqui. Ele vai dar um erro se eu tirar a interrogação, mas... Ali para valer, a gente não vai ter possibilidade de nenhuma variável não existir. Todas vão existir. Então, aqui eu tenho que mudar essa lógica para inputDescription. Se ela for diferente de undefined.

**[12:01]** Porque o valor que não vai vir lá do rest, por exemplo, vai ser undefined. Então, se for diferente de undefined, a gente joga lá para a descrição qualquer que seja o valor. Pronto. Vamos ver aqui se vai passar. Passou. Vamos só salvar aqui para poder forçar novamente. Beleza. Vamos pegar aqui o caso da exclusão. A exclusão é bem simples. Não vale nem a pena a gente desenvolver do zero. Está aqui um exemplo de exclusão. Vou criar ali uma categoria, insiro no repositório. Faço o remove e depois faço o teste lá, consultando o repositório para ver se é nulo. Já passou também. Para poder fazer o get. Aqui a gente não está preocupado com erro, a não ser que tivesse algum tratamento de erro, mas não tem nada desse tipo.

**[12:51]** Então, vou criar uma categoria. Por isso que o teste da ErrorBuilder é bom. Não precisa mais se preocupar. Só quero criar uma categoria aqui e ver se o meu presenter vai bater com os valores que estão aqui. Inclusive, o que ele está cheando aqui por conta... O meu presenter não tem... Agora que está a questão. Não tinha colocado um isActive nele? Ah, não coloquei. Então, até bom que agora nos testes a gente vai fazendo as suas verificações. Então, aqui isActive igual a true. Pegamos o isActive aqui também. Ou melhor, igual a true, que é a bolha. Agora passou. É só fazer as verificações.

**[13:38]** E o nosso método searching que tem aqui dois casos. Só nós temos dois cenários para serem avaliados. Primeiro, a gente está brincando ali com as categorias sem fazer um filtro, sem fazer uma ordenação olhando o createdAt. E depois, o unsorted. E a gente tem um filtro no caso aqui. No caso dessa, não, a gente não tem filtro. Então, a gente pode colocar assim, descreve... search method para poder descrever vários cenários aqui para poder brincar. Então, eu posso colocar um primeiro cenário de... Como a gente vai ter um testEach para cada cenário, eu vou colocar mais um describe ainda.

**[14:32]** Então, eu vou colocar assim. Should return categories using... Ou melhor, should return... Should return categories using... Started categories by createdAt. Pela data de criação. Tá bom. Então, esse aqui vem no nosso describe. Então, aqui nós vamos acessar lá a nossa fixture.

**[15:23]** Pegando. Aqui vai ser um objeto. Eu consigo capturar aqui o meu mapa de entidades e o meu arrange. A gente precisa das entidades aqui nesse caso para poder fazer o nosso cadastro. Então, vamos pegar aqui o beforeEach. O copilot está afiadinho, né? Aqui vai ser um bookInsert. Como eu tenho um mapa de entidades, ele vai ser um objeto. Posso pegar somente os valores para poder pegar somente as categorias e fazer o salvamento. Beleza. Aí, agora a gente chega aqui com o teste each. Fazendo um arrange. Aí, eu posso fazer o mesmo texto daqui de cima. Só mudando a frase.

**[16:11]** Então, quando... carryPatterns ou sendData vai ser alguma coisa. Aí, eu tenho aqui o async com o sendData e o expect. Acho que eu comi uma bola aqui com chave. Então, aqui a gente vai fazer a execução do controller método search passando o sendData. Você vai ver que ele tem o mesmo tipo de dado. Não vai dar erro. Aqui esse sendData sempre está revezando ali com o page e pairPage.

**[17:01]** Então, vou ter aqui o presenter lá que vai ter a listagem. Aquele listPresenter que nós criamos. Então, aqui vamos quebrar o expect. Que do expect nós temos as entidades esperadas e o restante das propriedades de paginação ali. PaginationProps. Vamos pegar aqui o caso da listagem porque quando a gente... Aqui no expect eu tenho as entidades esperadas e aqui as outras propriedades que são esse mira. Depois a gente vai tratar isso. Então, agora fica fácil porque a gente pode pegar...

**[17:49]** Eu espero que o presenter tenha um newCategoryCollectionPresenter passando o que é necessário para ele. Deixa eu tirar essa chave, inclusive. O que eu preciso passar aqui. O que ele não encontrou? Não importei? Agora foi. Eu preciso de passar as propriedades mais os itens. Então, eu posso falar que itens vai ser todas as minhas entidades que eu tenho aqui. Porque eu tenho um array delas.

**[18:35]** Eu posso pegar cada entidade e converter para o category output que ele vai estar dentro da nossa coleção. Então, aqui vai ser entities.map. Passando para cada entidade, a gente chama lá o category output mapper fazendo um toOutput. Inclusive, aqui dá até para acumular a função. Eu passo a função diretamente, fica mais simples. E a gente passa o restante das outras propriedades.mira. Aqui a gente não vai lidar com esse mira. Então, eu passo ele dessa forma aqui. Agora está faltando fechar essa parte de bola. Olha só que legal isso. Então, eu estou avaliando aqui. O primeiro cenário que eu não estou passando nada, ele vai vir tudo invertido.

**[19:26]** E aí eu vou ter a primeira página porque eu não passei nada na primeira página. Vou ter uma página só porque são quatro registros, mas o perpêndice está como 15 e está como 4. Depois a gente começa a analisar o perpêndice com 2. E aí vamos fazendo a variação. Agora a gente pode fazer a mesmíssima coisa. Mesmíssima coisa. A gente vai retornar aqui. Precisa retornar. Return. Categories. Aqui eu quero usar. Paginação, Sorting Filter.

**[20:13]** Então, vai mudar aqui que a gente vai usar. Range Unsorted. Mas o restante é igual. Olha só. Dali até para a gente poder abstrair isso aqui também. Poderia ficar em uma função aqui dentro, reduzindo o código. Mas a gente olha aqui para o teste e tem 171 linhas. Eles estão em paralelo. Toda a complexidade está abstraída. Se a gente colocasse aqui, ia ficar muito complicado. Então, uma fixture, no mínimo que seja uma organização de dados, ali fica bem melhor para poder continuar trabalhando com os testes. E a gente é incentivado a testar mais coisas. Porque a gente pode testar outros cenários aqui.

**[21:00]** Eu vou incluindo, sabendo que o meu teste já está ajustado. Agora, se eu coloco tudo aqui, acaba se confundindo as coisas. Acaba ficando mais complicado. Então, a gente testou todos os cenários. Nós temos criação, atualização, exclusão, pegar uma categoria e fazer toda a busca. E a gente vai ver justamente o ganho lá com o end-to-end. Então, essa aula aqui ficou um pouco maior para a gente poder fechar todos esses testes de integração. Então, vamos seguir nossa saga. É isso aí. E até a próxima.

---

← [Criando fixture para categoria](../m11-api-rest-de-categoria/f344-m11-a12-criando-fixture-para-categoria.md) · [Rodando API em dev e ativando env de dev](../m11-api-rest-de-categoria/f344-m11-a14-rodando-api-em-dev-e-ativando-env-de-dev.md) →
