---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Api GraphQL - Membro de Elenco"
aula: 5
titulo: "Testes e2e da query SearchGenre"
duracao: "04:59"
status: transcrita
conteudo_id: 12709
video_id: "6c42c655-5445-4e13-a59f-ee8eb0394c64"
temas: []
---

# Testes e2e da query SearchGenre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Api GraphQL - Membro de Elenco](f337-m16-api-graphql-membro-de-elenco.md)

← [Criação do arquivo SearchCastMember.graphql para testes](../m16-api-graphql-membro-de-elenco/f337-m16-a04-criacao-do-arquivo-searchcastmember-graphql-para.md) · [Implementação da query SearchGenre](../m16-api-graphql-membro-de-elenco/f337-m16-a06-implementacao-da-query-searchgenre.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso, e nessa aula nós trabalharemos na implementação da classe SearchCategoryTest, seguindo aquele mesmo padrão. Nós vamos usar como referência a classe SearchCategoryTest. Então, nós vamos copiar todo esse conteúdo, onde nós já temos aqui, por exemplo, os InlineData, com a massa de teste que nós iremos utilizar para verificar a ordenação, a pesquisa, e assim por diante, paginação, entre outros, e nós temos aqui também a parte de ordenação. Então, nós temos esses dois testes. Nós temos aqui alguns exemplos, que são mais relacionados a gêneros e categorias, mas eu vou manter aqui esses mesmos valores, porque nós já temos aqui toda a estrutura, toda a massa de teste montada, para nós testarmos com todos os valores esperados, e assim por diante. Mas, eu recomendo que você altere, que você verifique novos valores, até para testar de uma forma mais ampla o funcionamento da nossa API. Então, vamos lá. Nós vamos copiar aqui todo esse conteúdo, então, desde a parte da Collection, até o final da classe, e nós vamos navegar agora até o SearchCastMemberTest, que nós criamos nas aulas anteriores, porém sem implementação, e nós vamos substituir aqui todo o conteúdo dessa classe, e agora faremos aquela substituição que nós já estamos acostumados. Então, toda ocorrência de categoria será substituída por lembrando das variações, letra minúscula, letra maiúscula, e assim por diante, tá? Então, vamos garantir aqui que todas as ocorrências serão substituídas corretamente. Beleza, replace all, e agora sim, eu acho que tudo já está substituído

**[01:42]** de forma adequada, vamos só importar as classes, né, ou as namespaces que nós precisamos importar. Beleza, e agora, claro, nós precisamos ajustar aqui algumas propriedades. Nós não temos a propriedade Description e nem a propriedade Exactive, porém nós temos a propriedade Type. Porém, algo que nós podemos observar é o seguinte, quando nós fazemos uma verificação desse tipo, nós temos aqui um erro, porque esse type é diferente desse type, tá? No nosso Output Item, que é o retorno da nossa API, nós recebemos um Cast Member Type, se nós verificarmos aqui, nós temos ele definido lá no nosso Catalog Client, tá? Então, o retorno da nossa API é definido de acordo com os tipos que nós colocamos lá no nosso schema, e aí o Strawberry Shake, que é o Package que nós estamos utilizando, cria esses tipos, essas classes internamente aqui, durante o processo de compilação, e nos fornece essas informações.

**[02:43]** Porém, nós não temos uma correspondência desse Enum Type, que foi gerado automaticamente, novamente, nós temos aqui esse Cast Member Type, porém, se nós observarmos, ó, nós temos que a Namespace é FC Boltflix Catalog E2E Testes. Diferente aqui do nosso Expected Type, esse Expected Type aqui, ele vem, vamos verificar aqui, ele vem aqui do nosso Get Cast Member Model List, e esse Cast Member Model está definido lá no nosso projeto de infraestrutura, tá? Então, vamos verificar aqui, novamente, esse Type, eu vou navegar até lá, nós temos definido aqui infra.data.es.models, e se nós observarmos aqui, esse Cast Member Type, na verdade, ele vem lá do nosso domênio. Então, o projeto de infraestrutura, onde nós temos esse Cast Member Model aqui, importa esse Cast Member Type lá do nosso domênio, tá? E esses dois Enums, eles são diferentes, nós temos o Enum gerado pelo Strawberry Shake, e o Enum do nosso domínio. Uma forma muito simples de nós fazermos, seria comparar os valores, ou então, comparar aqui o ToString, nós podemos utilizar o G, quando nós colocamos o G aqui, nós estamos transformando o valor daquele Enum em uma String, tá? Então, se nós usarmos esse ToString, nós teremos uma comparação válida. Eu vou, inclusive, copiar isso daqui, e vou substituir aqui, nesse outro caso de teste, tá? E agora, nós temos um erro, porque nós não temos esse alias definido, esse repositório de DOs, então nós vamos colocá-lo aqui, apontando para FC, CodeFlix Catalog, infra, né? Melhor

**[04:29]** dizendo Domain, nós definimos o repositório do nosso domínio, e aqui nós temos já o nosso alias corretamente definido, e dessa forma, os nossos testes já estão prontos, nós não temos aqui nenhum erro de compilação, mas claro, nós precisamos verificar se eles vão rodar adequadamente, de acordo com o que nós implementarmos, tá? Nós ainda precisamos implementar o nosso método, lá no nosso API Adapter, e nós faremos isso na próxima aula, portanto, vejo você lá.

---

← [Criação do arquivo SearchCastMember.graphql para testes](../m16-api-graphql-membro-de-elenco/f337-m16-a04-criacao-do-arquivo-searchcastmember-graphql-para.md) · [Implementação da query SearchGenre](../m16-api-graphql-membro-de-elenco/f337-m16-a06-implementacao-da-query-searchgenre.md) →
