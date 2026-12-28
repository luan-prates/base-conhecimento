---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Agregado de Membro de Elenco"
aula: 1
titulo: "Introdução e criação da fixture para os testes unitários"
duracao: "06:39"
status: transcrita
conteudo_id: 12687
video_id: "1c1595f7-10a4-4732-b36b-2db02eb698da"
temas: []
---

# Introdução e criação da fixture para os testes unitários

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Agregado de Membro de Elenco](f337-m14-agregado-de-membro-de-elenco.md)

← [Testes manuais](../m13-cdc-agregado-de-genero/f337-m13-a16-testes-manuais.md) · [Testes unitários da entidade de Membro de Elenco](../m14-agregado-de-membro-de-elenco/f337-m14-a02-testes-unitarios-da-entidade-de-membro-de-elenco.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso, e seja muito bem-vindo também a mais um módulo. Nós estamos iniciando aqui o módulo sobre o agregado de membro de elenco. Então nós iremos criar a classe CastMember, assim como nós criamos na Paródia e Muito Catálogo de Vídeos, e ela é uma classe muito simples, nós não temos ali relacionamentos, pelo menos não do lado dessa entidade, da classe CastMembers, então nós teremos ali simplesmente as propriedades id, name, o tipo, que pode ser ator ou diretor, e a data de criação, certo? Mas claro, nós iremos começar trabalhando nos testes unitários, lembrando que primeiro nós vamos trabalhar na camada de domínio, e depois nós trabalharemos na camada de aplicação, faremos tudo isso em um único módulo, porque essas duas camadas, elas são relativamente simples, pelo menos nesse projeto.

**[00:49]** Então vamos lá, nós iremos começar aqui na pasta de testes, iremos trabalhar na pasta de testes unitários, e aqui dentro da pasta Domain, nós teremos o seguinte, um novo diretório aqui na pasta Entity, que será o diretório CastMember, para seguir o mesmo padrão, e aqui dentro nós teremos duas classes, que será a classe CastMemberTest, que conterá a implementação de fato dos testes, e teremos uma classe auxiliar que será a classe CastMemberTestFixture. Nessa classe de Fixture nós colocamos todos aqueles métodos que possibilitam a criação dos nossos testes, para manter o nosso código mais organizado, como por exemplo, a criação de uma instância de CastMember com valores válidos e aleatórios, e é isso que nós teremos aqui dentro dessa classe, e nessa aula nós trabalharemos simplesmente nessa Fixture, nós implementaremos esse método, que vai criar uma instância de CastMember, e essa instância será utilizada nos nossos testes, nós podemos utilizar os dados, as propriedades dessa instância, para criar uma outra instância e verificar se a instanciação foi feita com sucesso ou não, e nós podemos ir alterando propriedade a propriedade, e validando, por exemplo, as mensagens de erro para alguns campos inválidos, como por exemplo, o ID diferente de um valor válido, como por exemplo, um ID vazio, certo?

**[02:13]** Então vamos lá, nós teremos aqui o seguinte, nós teremos primeiro, seguindo o mesmo padrão das outras Fixtures, nós teremos o seguinte, nós teremos aqui um DataGenerator, assim como nós temos para a categoria TestFixture, nós teremos aqui também um DataGenerator para CastMember, então vamos criar esse DataGenerator primeiro, e esse DataGenerator está dentro do nosso projeto de teste compartilhado, nós teremos aqui CastMember DataGenerator, beleza? Vamos verificar aqui se nós conseguimos aproveitar alguma coisa dos outros DataGenerators, vamos pegar aqui esse DataGenerator base, e nós teremos primeiramente um método para obter um nome válido, nós precisamos de um nome para o nosso CastMember, então nós teremos aqui o método getValidName, onde nós vamos obter aqui a partir de faker.name e aqui fullName, beleza?

**[03:13]** Esse faker, ele vem do nosso DataGenerator base, onde nós configuramos aqui o nosso faker para utilizar a linguagem PT-BR, e nós temos um método aqui para obter um booleano aleatório também. Além disso, nós precisamos de um CastMemberType, nós teremos o enum, como eu já expliquei, o tipo pode ser ator ou diretor, esse é o enum, e nós precisamos de obter um CastMemberType aleatório, então nós teremos o seguinte aqui, nós vamos ter um método getRandomCastMemberType, que vai retornar o nosso enum, que nós ainda não criamos, e esse enum, ele será criado a partir de um número aleatório, e esse número aleatório será 1 ou 2, tá? Então, se eu não me engano, o diretor é o CastMemberType com id 1, e o ator com id 2, beleza?

**[04:01]** Então, dessa forma, nós teremos aqui o nosso tipo aleatório. E agora, por fim, basta nós criarmos uma instância, propriamente dita, do nosso CastMember, tá? Para isso, nós utilizaremos aqui um alias, já que CastMember também é uma namespace, então, por isso, nós precisamos desse alias, nós teremos aqui, então, um using, né? Deixa eu colocar aqui o using antes, a declaração da namespace, using domainEntity vai ser igual a fcCodeFlipCatalog domainEntity, beleza? E nós teremos aqui o nosso CastMember. Bom, no construtor, nós iremos passar um id, um nome válido e um CastMemberType aleatório aqui, beleza?

**[04:46]** Nós temos a opção também, ou melhor dizendo, nós teremos a opção de passar a data de criação, mas nós temos dois construtores. Nós, na verdade, teremos esse construtor que recebe essas três propriedades e seta a data de criação como sendo a data atual, e teremos um outro construtor onde nós informamos explicitamente a data de criação. É importante nós termos essa opção, porque nós estamos replicando dados que já foram gerados lá no Admin Catalogo de Vídeos e nós vamos precisar passar explicitamente a data de criação desse registro lá no Admin Catalogo de Vídeos, beleza? Mas, para simplificar também para os nossos testes, nós teremos essa opção aqui de não informar a data de criação. Então, beleza. O nosso Data Generator aqui já está criado com sucesso. Agora nós teremos um método para a nossa feature, que será o método, deixa eu pegar aqui, GetValidCastMember.

**[05:39]** Mas antes nós precisamos criar uma instância do nosso Data Generator, que eu estou fazendo aqui agora, beleza? E agora nós teremos, de fato, o nosso GetValidCastMember. Então, deixa eu colar aqui. A única coisa que ele faz é chamar o método que nós acabamos de criar lá no nosso Data Generator, tá? Então, a nossa feature já está pronta. Para completar aqui, para nós finalizarmos essa aula, vamos criar simplesmente a nossa FeatureCollection, nossa CollectionDefinition, que será a seguinte, seguindo o mesmo padrão, o nome da nossa Collection, ela vai ser o nome da própria Feature, e aqui nós precisamos de declarar essa classe que implementa um ICollectionFeature de CastMemberTestFeature.

**[06:24]** Beleza? E agora sim nós podemos começar a trabalhar nos nossos testes unitários. Teremos aqui mais facilidade, mais liberdade, já que nós já temos o método que nos fornece uma instância válida de CastMember. Eu espero que você tenha gostado, e nós nos vemos na nossa próxima aula.

---

← [Testes manuais](../m13-cdc-agregado-de-genero/f337-m13-a16-testes-manuais.md) · [Testes unitários da entidade de Membro de Elenco](../m14-agregado-de-membro-de-elenco/f337-m14-a02-testes-unitarios-da-entidade-de-membro-de-elenco.md) →
