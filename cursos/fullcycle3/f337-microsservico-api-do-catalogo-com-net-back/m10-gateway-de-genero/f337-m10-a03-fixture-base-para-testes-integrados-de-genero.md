---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Gateway de Gênero"
aula: 3
titulo: "Fixture base para testes integrados de Gênero"
duracao: "07:45"
status: transcrita
conteudo_id: 12020
video_id: "a1989aef-7b85-4ceb-bcf1-95a5da2426be"
temas: []
---

# Fixture base para testes integrados de Gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Gateway de Gênero](f337-m10-gateway-de-genero.md)

← [Gerenciamento de índices no ElasticSearch para os testes de integração](../m10-gateway-de-genero/f337-m10-a02-gerenciamento-de-indices-no-elasticsearch-para-os.md) · [Testes de Integração do SaveGenre](../m10-gateway-de-genero/f337-m10-a04-testes-de-integracao-do-savegenre.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso. E na aula de hoje nós vamos começar de fase a trabalhar dentro do projeto de teste de integração. Agora nós já temos uma classe de extensão que nos entrega vários métodos relacionados ao Elasticsearch, mais especificamente ao índice de gênero. Então, nós já conseguimos gerenciar esse índice bem facilmente. Portanto, nós podemos aqui criar um diretório chamado JRE dentro do projeto de teste de integração e começar a criar os nossos cenários de teste. Primeiramente, nós teremos um outro diretório, que será o diretório Common, onde nós criaremos a nossa classe de Base Feature. E essa classe é aquela classe que contém tudo aquilo que é necessário e compartilhado por todos os cenários de testes relacionados à entidade de gênero.

**[00:46]** Lembrando que nós estamos no contexto de teste de integração, onde nós testamos desde a camada de aplicação até a camada de infraestrutura. Então, vamos criar essa classe. Essa classe será chamada Genuine Test Feature. E assim como todas as outras features desse projeto, nós iremos estender de Base Feature, que é a classe mais básica de todas aqui que nós criamos para nos auxiliar nos projetos, ou melhor, nos cenários de testes desse projeto. E o que essa Base Feature nos entrega é um Service Provider já configurado de acordo com aquilo que nós precisamos. Temos o In-Memory Settings aqui e nós adicionamos as dependências necessárias para os testes. Então, temos aqui a Base Feature. E agora, especificamente para gênero, o que nós precisamos ter?

**[01:34]** Nós precisamos, claro, de ter o nosso índice de gênero criado lá no Elasticsearch. Antes de qualquer cenário ser executado, nós precisamos garantir que esse índice tenha sido criado. Então, para nós fazermos isso, nós vamos ter aqui um construtor. Public Genuine Test Feature. E nós faremos o seguinte, nós vamos obter uma instância do nosso Elastic Client obtida a partir do nosso Service Provider. O Service Provider que eu acabei de mostrar aqui da Base Feature. Beleza, então deixa eu copiar aqui a referência. Nós acessamos o Service Provider, chamamos o método GetRequiredService e passamos aqui a interface IElastic Client, que é a interface do nosso client. Esse cara aqui nós precisamos declará-lo. Então, vamos declarar como uma propriedade pública mesmo.

**[02:23]** IElastic Client, beleza. Com o nome Elastic Client. Vamos colocar aqui um Get. Perfeito. Eu acho que nós podemos até, inclusive, colocar um Region. Nós estamos simplesmente setando aqui. Ah sim, nós não podemos porque nós estamos utilizando Properties Públicas. Então, vamos remover. Vamos olhar aqui, Properties Cannot Be Read Only. Beleza. Então, vamos deixar dessa forma. Logo em seguida, nós também precisamos de gerar uma classe para nos auxiliar com a geração de dados. Qual classe que é essa? A classe Data Generator. Nós temos uma classe que é compartilhada entre todos os nossos testes. Relembrando aqui, no teste Shared, nós temos aqui o Data Generator Base e nós temos alguns Data Generators mais específicos.

**[03:12]** Específicos para Category, específicos para Genuine Data Generator e esse cara aqui que nós vamos utilizar nessa fixture. Então, vamos voltar aqui. Vamos declarar essa propriedade. Beleza, Genuine Data Generator. Nós chamaremos simplesmente de Data Generator. Vamos aqui ter um Get Público, tá? Porque nós vamos precisar acessar essa instância fora dessa fixture e agora nós vamos instanciar. Data Generator é igual a New Genuine Data Generator sem nenhum segredo. E por fim, agora que nós já temos essas duas instâncias aqui, nós vamos chamar o nosso Elastic Client e chamar o Create Genuine Index Async que foi o método que nós criamos na aula anterior. Esse método é assíncrono. Nós não conseguimos utilizar a Wait dentro de um construtor.

**[03:59]** Portanto, basta nós chamarmos aqui Get Awaiter e Get Result, tá? Nós poderíamos chamar também simplesmente Wait. Porém, esse cara aqui, caso aconteça algum problema, ele não nos mostra toda a Stack Trace do problema que aconteceu, tá? Então, vamos aqui dar esse Get Awaiter, Get Result. Ele também não nos envia a exceção que de fato causou o problema inicial. Então, é melhor nós colocarmos assim, que ele já coleta todas as exceções que foram lançadas nessa execução, caso alguma exceção aconteça, claro. Perfeito. Agora nós já temos o setup para os nossos testes. Esse construtor aqui, ele pode ser executado para uma única, antes, na verdade, de rodar todos os testes de uma única classe, tá?

**[04:49]** Caso nós utilizamos uma Class Fixture ou caso nós utilizemos uma Collection que está no escopo de uma única classe de teste. Caso a gente tenha uma Collection e a gente referencia essa Fixture nessa Collection e essa Collection ela se estenda a várias classes de teste, esse construtor vai ser executado uma única vez para todas essas classes de teste, tá? Então, a gente ganha com isso performance. Então, antes de executar todos esses testes dessas diversas classes, nós iremos criar esse índice. Não é necessário, não é obrigatório, na verdade, nós utilizarmos essa abordagem. Na verdade, nós utilizamos Collections para os nossos testes, porém, muitas vezes, nós temos uma Collection no escopo de uma única classe. Então, acaba que vai ser executado uma única vez para aquela classe, terminar a execução de todos os testes daquela classe, essa Collection, ela é feita dispose dessa Collection e, por isso, nós teremos aqui um MyDisposable, porque é importante que, ao fazer o dispose dessa classe, vamos implementar aqui, a gente consiga excluir o gênero que nós criamos, tá?

**[05:56]** Para que a gente não tenha ali um índice criado de forma desnecessária e não atrapalhe nenhum outro teste que possa utilizar esse índice, por exemplo. Então, nós vamos aqui chamar o DeleteGenuineIndex no dispose. Então, relembrando, essa ficha ali é distanciada no momento em que a Collection é iniciada, no momento em que nós começamos a execução de uma classe que pertence a uma Collection que referencia essa ficha e essa ficha, ela é feita dispose dessa ficha no momento em que todos os testes são executados relacionados àquela Collection, tá? Beleza? Temos aqui já o nosso DeleteGenuineAsync e nós vamos ter um método, também muito importante, que é para excluir todos os documentos dentro desse índice.

**[06:43]** Ao executar um cenário de teste, nós queremos que todos os documentos que possam ter sido criados no decorrer desse cenário sejam excluídos para que o próximo cenário de teste consiga começar a execução também sem nenhum estado prévio deixado por algum outro cenário de teste, tá? Então, vamos aqui copiar esse método e é o DeleteAll que vai ser chamado no próprio dispose da classe de teste ou ao finalizar o cenário de teste, tá? Isso aqui nós precisamos colocar de forma explícita lá no nosso teste. Beleza? Vamos aqui importar esse CategoryModel que nós já criamos também na aula anterior. Na verdade não é Category, né? Na verdade é GenuineModel. Nós estamos trabalhando com gêneros. Então é isso.

**[07:28]** Para a nossa classe Basic de Feature nós teremos essas operações. Caso a gente veja alguma outra operação que seja necessária para mais de um cenário de teste para mais de uma classe a gente vem e adiciona nessa Basic Feature. Eu espero que você esteja gostando. Nós nos vemos na nossa próxima aula.

---

← [Gerenciamento de índices no ElasticSearch para os testes de integração](../m10-gateway-de-genero/f337-m10-a02-gerenciamento-de-indices-no-elasticsearch-para-os.md) · [Testes de Integração do SaveGenre](../m10-gateway-de-genero/f337-m10-a04-testes-de-integracao-do-savegenre.md) →
