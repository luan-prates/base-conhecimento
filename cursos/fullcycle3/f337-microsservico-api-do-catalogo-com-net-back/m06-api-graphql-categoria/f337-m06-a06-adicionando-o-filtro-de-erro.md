---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Api GraphQL - Categoria"
aula: 6
titulo: "Adicionando o filtro de erro"
duracao: "04:45"
status: transcrita
conteudo_id: 11715
video_id: "5288b9a6-8f40-42f1-9f93-b3dea94225b2"
temas: []
---

# Adicionando o filtro de erro

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Api GraphQL - Categoria](f337-m06-api-graphql-categoria.md)

← [Query SearchCategory](../m06-api-graphql-categoria/f337-m06-a05-query-searchcategory.md) · [Adicionando o projeto de teste e2e na solution](../m06-api-graphql-categoria/f337-m06-a07-adicionando-o-projeto-de-teste-e2e-na-solution.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso, e na aula de hoje nós vamos fazer um pequeno ajuste na nossa API, nós vamos simplesmente mudar a forma como as mensagens de erro são exibidas aqui quando nós temos um problema em uma mutation ou em uma query, beleza? Eu estou com Banana Cake Pop, da forma como nós deixamos na aula anterior, aberto aqui no meu navegador, e eu gostaria de executar essa mutation save category, porém passando esse name aqui vazio, e nós temos uma validação no domínio que não nos permite criar uma categoria com o nome vazio. Então, ao executar, nós temos uma mensagem de erro, claro, dentro do payload da nossa resposta, nós temos um array de errors, e aqui no primeiro objeto desse array, primeiro e único objeto, nós temos o campo message com a mensagem Unexpected Execution Error, que não nos diz nenhuma informação importante ou que nos ajude a identificar o problema que aconteceu.

**[00:55]** Nós temos aqui o campo extensions, e dentro nós temos o message, aí sim, com a mensagem que é exposta ou com a mensagem que é emitida lá no nosso domínio, né? A mensagem name should not be empty or null. Eu acho que faria muito mais sentido nós passarmos essa mensagem para o campo message principal aqui do nosso response, beleza? Então é isso que nós vamos fazer agora, nós vamos ajustar esse response. Eu vou fechar, aqui o BananaCakePop, beleza? E antes de nós, de fato, fazermos essa alteração, eu gostaria simplesmente de ir aqui na pasta common, na classe SearchPayload que nós criamos na aula anterior, e colocar um abstract aqui. Abstract, porque no momento em que eu estava criando essa classe, eu disse pra você que essa classe seria abstrata, porém eu não coloquei o abstract aqui.

**[01:45]** Beleza, já ajustado aqui, vamos voltar até Program, e nós vamos agora criar dentro do nosso projeto API uma nova pasta, chamada Filters, e nós iremos adicionar uma classe aqui chamada GraphQLErrorFilter. E o HotChalkLatch, ele nos permite customizar as mensagens de erro, criando e registrando uma classe que implemente IErrorFilter. IErrorFilter, beleza? Deixa eu verificar aqui, vamos implementar a interface, nós temos que implementar um método onError, que retorna um IError, e recebe também um IError.

**[02:32]** E aqui dentro nós vamos retornar essa própria instância, própria instância de erro que nós estamos recebendo, error. Porém esse cara aqui, ele possui alguns métodos que nos permite sobreescrever alguns campos, então nós podemos sobreescrever o exceptions, podemos sobreescrever o withPath, e podemos sobreescrever o message, através do método withMessage, que é exatamente o que nós queremos. E aqui, o que nós queremos exibir na nossa mensagem, é a mensagem que vem da nossa exceção. Para isso nós vamos chamar o próprio error, nós vamos aqui navegar até exception, e nós vamos navegar até message. Então o que nós queremos exibir no campo message, é a mensagem da exceção de fato. Nós vamos colocar aqui um ponto de interrogação, porque esses campos são nullables, e caso eles sejam nulos, caso nós não tenhamos essa informação por algum motivo, aí nós vamos se tornar uma mensagem genérica, que é unexpected error, beleza?

**[03:31]** Unexpected error. E por fim nós precisamos registrar esse cara, então vamos até program, e vamos aqui ao final, colocar um addErrorFilter, passando o GraphicalErrorFilter conforme nós criamos, e é isso, vamos remover os usings que nós não estamos utilizando mais, vamos rodar a nossa aplicação, sempre demora um pouquinho para compilar, para abrir o navegador, então vamos aguardar que seja concluído esse processo. Beleza, agora sim o nosso navegador já abriu. Deixa eu ajustar aqui a janela para que a gente consiga visualizar bem. Agora nós vamos executar novamente a nossa mutation, e quando nós executamos, a mensagem que aparece aqui no campo principal é Essa mensagem é exibida aqui novamente dentro de Extensions, mas não há nenhum problema com isso, tá?

**[04:26]** E a ideia da aula era justamente essa, era mostrar que tem como nós customizarmos as mensagens de erro que nós recebemos no response, caso aconteça alguma falha, ou seja de negócio, seja alguma exceção qualquer, no nosso domínio, na nossa aplicação. Eu espero que você esteja gostando, vejo você na nossa próxima aula.

---

← [Query SearchCategory](../m06-api-graphql-categoria/f337-m06-a05-query-searchcategory.md) · [Adicionando o projeto de teste e2e na solution](../m06-api-graphql-categoria/f337-m06-a07-adicionando-o-projeto-de-teste-e2e-na-solution.md) →
