---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Gateway de categorias"
aula: 12
titulo: "Implementação do SearchCategory - Ordenação"
duracao: "08:07"
status: transcrita
conteudo_id: 11709
video_id: "d42a7c43-e7f1-48ac-a8ff-c834d65087f9"
temas: []
---

# Implementação do SearchCategory - Ordenação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Gateway de categorias](f337-m05-gateway-de-categorias.md)

← [Implementação do SearchCategory - Filtro](../m05-gateway-de-categorias/f337-m05-a11-implementacao-do-searchcategory-filtro.md) · [Introdução](../m06-api-graphql-categoria/f337-m06-a01-introducao.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso, e nessa aula nós iremos adicionar a ordenação a nossa busca de categorias lá no Elasticsearch. Bom, o client do Elasticsearch, ele nos fornece o método que é o método search. E neste método search, nós passamos uma expression especificando a direção e qual que é o campo que será utilizado para a ordenação. Então nós vamos colocar aqui uma expression onde eu tenho o S, e eu vou colocar aqui ascending, que é a ordem que eu desejo fazer a ordenação. E eu vou colocar agora o campo através de uma outra expression, e no nosso caso o campo será name, neste exemplo aqui. Porém, nós sabemos que o campo name é multifield, e para a ordenação nós precisamos de um campo do tipo keyword.

**[00:46]** Então nós vamos especificar o sufix para que ele considere o campo do tipo keyword, e não o campo do tipo text, o qual nós utilizamos para o fulltext search. Beleza, agora imagine que nós queremos também que além da ordenação por nome, caso o nome seja repetido, caso o nome seja o mesmo, ele faça uma ordenação por id. Para esse cenário, basta nós adicionarmos aqui uma nova linha e continuarmos a expression. Vamos colocar ascendente também, e nós vamos colocar aqui o campo id, então ele vai ordenar por nome, e depois por id. Bem simples né? Porém, no nosso caso nós estamos recebendo um search input, onde o usuário pode nos enviar o campo que ele deseja utilizar como base para a ordenação, e também a ordem, a direção dessa ordenação.

**[01:32]** Então nós vamos extrair essa expression para o método, vamos clicar aqui em quick actions refactoring, vamos extrair o método, esse método será o buildSearchExpression, beleza. Vamos já colocar aqui os argumentos, que serão o orderBy, que é o campo, o searchOrder, e é isso, nós precisamos somente desses dois. Nós vamos já passar aqui os valores, que serão inputOrderBy, e depois inputOrder. Excelente, agora nós vamos refatorar esse método aqui, nós vamos manter essa mesma expression que nós já fizemos, porque essa daqui é a expression padrão, deixa eu só ajustar aqui para nós termos uma switch expression.

**[02:28]** Aqui nós vamos ter uma dependência do orderBy, e eu vou colocar toLower, para a gente não ter problema de uppercase ou lowercase, então sempre vai ser toLower e order. Excelente, vamos colocar um switch, beleza, vamos abrir aqui chaves, eu vou remover esse ponto e vírgula, e vou fechar chaves. Esse daqui já é o caso padrão, já é o caso default, para o caso default nós colocamos um underline, e é isso. Vamos só colocar aqui um ponto e vírgula no final, beleza, nós já não temos nenhum erro de compilação. Para ficar um pouco mais claro, eu vou colocar sort, ao invés de s somente, e agora eu vou ajustar também a indentação.

**[03:14]** Vamos colocar assim, acho que talvez assim fique melhor mesmo, vamos manter da mesma forma que eu acho que fica até mais claro, qualquer coisa nós alteramos depois. Então vamos lá, para o caso em que o usuário nos envie name e ele queira a direção em ordem ascendente, nós teremos o seguinte, nós teremos aqui esse mesmo sort, na verdade é a mesma expressão, esse daqui é o caso default, então para o caso do usuário nos enviar name e enviar ascendente, nós teremos exatamente o mesmo comportamento do caso default. Vamos aqui copiar, e vamos colocar a variação agora, do name em ordem descendente, e nós vamos alterar aqui ao invés de ascendent, nós vamos colocar descendent, beleza.

**[04:08]** Agora nós vamos colocar também por id, então eu vou copiar esses dois cenários aqui, só que agora eu vou alterar name por id. Agora nós teremos simplesmente a ordenação por id, então basta eu remover aqui essa parte do name, ótimo. E o usuário também tem a opção de pedir ordenação pela data de criação, então vamos colocar created at, em letras minúsculas, lembrando que nós temos o toLoad aqui, e ao invés de id, nós teremos created at. E é isso, nós já temos aqui o nosso BuildSortExpression pronto, e o nosso método de busca de categorias também já está finalizado. Agora nós precisamos verificar se está funcionando conforme nós esperamos, vamos dar um rebuild na solution, vamos esperar que o projeto compile, que ele esteja compilado com sucesso.

**[04:59]** Vamos aguardar, beleza, compilado com sucesso, vamos até a nossa teste Explorer, e eu vou executar aqui todos os testes relacionados a esse UseCaseSearchCategory, os testes relacionados aos testes de integração, relacionados a esse UseCase. Está executando... Bom, nós já temos aqui um problema, nós já temos um erro, e esses testes aqui são justamente os testes relacionados à ordenação, todos esses testes aqui são relacionados à ordenação, então nós precisamos entender esse cenário, vamos dar uma olhada. Bom, nós temos que a ordenação pela data de criação está falhando no caso da direção descendente.

**[05:48]** E aqui eu acho que caso você tenha feito o curso do Admin, você já deve imaginar qual é o problema. Lá no curso do Admin nós tivemos o mesmo problema relacionado à ordenação por data de criação, uma vez que para o cenário de teste nós geramos uma lista de categorias como exemplo, porém essa lista é gerada ali enquanto os testes estão sendo executados, e eles são gerados muito rápido, as categorias são geradas de forma muito rápida, e a data de criação acaba sendo persistida como sendo a mesma para muitos cenários, porque são criados ali muito próximos uns dos outros, as instâncias de categorias são criadas muito próximas umas das outras, e aí nós precisamos de um meio de aumentar o tempo entre a criação de uma categoria e outra.

**[06:37]** E a forma como nós encontramos, a forma mais simples eu suponho, seja nós irmos lá na nossa fixture, eu acho que essa é a fixture que nós precisamos, nós temos aqui um método para gerar uma lista de categoria model, e para isso nós vamos aqui nesse Select, colocar o seguinte, nós vamos retornar, continuar retornando esse mesmo cara aqui, beleza, deixa eu ajustar essa indentação, opa, nós temos aqui um parênteses errado, beleza, e aqui nós vamos colocar um Task Delay, então nós vamos esperar, nós geramos uma categoria, nós vamos esperar 5 milissegundos, e depois nós geramos a outra, GetAwaiter e GetResult, beleza, nós precisamos desse GetAwaiter e GetResult porque nós não estamos no método assíncrono, nós estamos no método síncrono, e é isso, eu espero que isso daqui já seja suficiente para nós não termos mais esse problema, então eu vou executar novamente, vamos esperar que os testes estejam executados, e agora sim, todos os testes foram executados com sucesso, se nós rodarmos novamente nós não teremos problema de novo, agora sim nós temos um cenário mais estável, eu espero que você tenha gostado, essa foi a ideia da aula de hoje, vejo você na nossa próxima aula.

---

← [Implementação do SearchCategory - Filtro](../m05-gateway-de-categorias/f337-m05-a11-implementacao-do-searchcategory-filtro.md) · [Introdução](../m06-api-graphql-categoria/f337-m06-a01-introducao.md) →
