---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Gateway de Membros de Elenco"
aula: 8
titulo: "Implementação do SearchCastMember"
duracao: "05:26"
status: transcrita
conteudo_id: 12704
video_id: "afe834ed-2c1b-47e9-80c2-f30fe4586e04"
temas: []
---

# Implementação do SearchCastMember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Gateway de Membros de Elenco](f337-m15-gateway-de-membros-de-elenco.md)

← [Testes de integração do SearchCastMember](../m15-gateway-de-membros-de-elenco/f337-m15-a07-testes-de-integracao-do-searchcastmember.md) · [Introdução e definição do Schema](../m16-api-graphql-membro-de-elenco/f337-m16-a01-introducao-e-definicao-do-schema.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso, e agora pra nós finalizarmos esse módulo, nós iremos criar a implementação do método searchAsync lá no nosso repositório. Então, vamos até source, vamos navegar até o projeto de infraestrutura.data.es, até repositórios e até castMemoryRepository, onde nós temos aqui o searchAsync, que ainda não foi implementado. Claro, nós vamos utilizar aqui um outro repositório como exemplo, no nosso caso repositório de categoria. Vamos copiar aqui toda essa implementação, beleza? Vamos colar aqui no searchAsync e vamos ir alterando o que nós precisamos de alterar. Primeiro, o método precisa ser assíncrono, depois nós vamos começar a trabalhar com seria castMemoryModel, né? castMemoryModel, beleza? Em seguida, nós vamos criar um searchOutput, mais um searchOutput agora de castMember, né? Nós estamos no repositório de castMember. Vamos alterar o nome aqui dessa lista, categorias para castMembers. Perfeito, vamos verificar aqui. Agora, eu acho que a única coisa que falta é nós criarmos esse buildSearchExpression. A busca nós estamos fazendo através do campo name mesmo, então vai permanecer igual, os parâmetros from e size permanecem iguais, e o search depende de uma função buildSearchExpression, e nós iremos ter a mesma implementação que nós temos aqui no repositório de categorias, que é uma implementação também muito parecida com a implementação que nós fizemos na aula anterior, tá? Dado o orderBy e o

**[01:40]** inOrder, nós fazemos a ordenação dessa searchDescription aqui, né? Então, nós aqui, por exemplo, para name e para a ordem ascendente, nós estamos fazendo a ordenação ascendente pelo name e também pelo id, tá? Para o caso de nós termos nomes iguais, nós ordenamos em seguida pelo id. E aqui é importante notar que nós temos o name.suffix keyword, porque nós só conseguimos fazer ordenação com base em campos do tipo keyword, quando nós estamos falando de strings, claro, né? Agora, se forem, por exemplo, números, aí nós já não temos esse problema. Então, nós precisamos aqui utilizar este campo keyword de acordo com o mapeamento que nós fizemos. Então, nós temos um campo do tipo text, que é o campo name. Neste campo, nós conseguimos fazer buscas por aproximação, nós conseguimos ter aquele rate enquanto nós estamos fazendo buscas. Já o campo keyword, ele nos permite fazer buscas exatas e também eles são utilizados para ordenação, beleza? Então, nós já temos aqui, agora, o nosso BuildSortExpression implementado. Nós ainda temos um determinado errinho aqui, porque aqui não é categoria model, aqui é CastMemberModel, tá?

**[02:59]** Agora sim, agora nós não temos erro de compilação. Vamos dar uma olhada nos nossos testes, não temos aqui, não alteramos nada, né? Nada que indique que algum dos testes possam falhar em termos de compilação. Então, agora nós vamos executar os testes, vamos verificar se tudo de fato está funcionando. Vamos até SurgCastMember, SurgCastMemberTest e aqui nós vamos executar somente os testes dessa classe. Eu já estou aqui com os containers rodando, beleza? Vamos verificar se nós vamos ter algum erro, algum probleminha. Executando aqui os testes, nós já temos aqui alguns casos de erro, né? Beleza, temos o único cenário de erro aqui dentro. Vamos verificar se nós temos o DeleteAll aqui certinho.

**[03:49]** O que pode ser, hein? Vamos executar novamente aqui, só pra verificar se é um erro que acontece de vez em quando, ou se esse erro está sempre acontecendo. Ah, sim, eu acho que eu já imaginei. Não, está certo aqui, o IDisposable, nós estamos fazendo o dispose corretamente e agora todos os testes passaram. Bom, eu imagino que possa ser algo relacionado ao comportamento do Elasticsearch, né? Nós temos aí uma consistência eventual, a consistência ela não é forte, não é uma consistência forte, então nós podemos ter algum erro do tipo em que nós salvamos o documento, depois nós não encontramos ou nós excluímos uma lista de documentos e depois quando nós fazemos uma busca logo em seguida nós recebemos aqueles documentos como retorno, tá? Pode ser algo do tipo, eu vou continuar executando alguns testes aqui, caso eu encontre algum problema eu vou fazer um commit e vou explicar esse erro, esse problema e qual foi a correção encontrada para esse problema no commit, tá? Mas, aparentemente, é isso, tá? Não vai mudar muito disso, até porque nós estamos seguindo a mesma lógica dos outros testes que nós fizemos. E dessa forma nós finalizamos esse módulo, então agora nós já completamos a parte de aplicação e de infraestrutura aqui da nossa aplicação, de infraestrutura mais relacionada ao gateway, né?

**[05:14]** Porque também nós vamos trabalhar depois nos adapters para nós criarmos a nossa API GraphQL, beleza? Eu espero que você esteja animado, que você esteja gostando e nós nos vemos no nosso próximo módulo.

---

← [Testes de integração do SearchCastMember](../m15-gateway-de-membros-de-elenco/f337-m15-a07-testes-de-integracao-do-searchcastmember.md) · [Introdução e definição do Schema](../m16-api-graphql-membro-de-elenco/f337-m16-a01-introducao-e-definicao-do-schema.md) →
