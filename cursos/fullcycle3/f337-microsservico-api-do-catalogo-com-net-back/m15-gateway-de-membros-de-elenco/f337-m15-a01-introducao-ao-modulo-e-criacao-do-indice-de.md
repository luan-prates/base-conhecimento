---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Gateway de Membros de Elenco"
aula: 1
titulo: "Introdução ao módulo e criação do índice de CastMember"
duracao: "07:51"
status: transcrita
conteudo_id: 12697
video_id: "dfd8db1b-d8e0-4c2b-8614-1fcefca17dc3"
temas: []
---

# Introdução ao módulo e criação do índice de CastMember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Gateway de Membros de Elenco](f337-m15-gateway-de-membros-de-elenco.md)

← [Implementação do use case SearchCastMember](../m14-agregado-de-membro-de-elenco/f337-m14-a10-implementacao-do-use-case-searchcastmember.md) · [Fixture base para testes integrados de CastMember](../m15-gateway-de-membros-de-elenco/f337-m15-a02-fixture-base-para-testes-integrados-de-castmember.md) →

## Transcrição

**[00:00]** Olá, seja muito bem vindo a mais um módulo aqui do nosso curso. Neste módulo nós iremos trabalhar na implementação do repositório de Cast Member. Nós já temos uma interface que nós definimos lá no nosso domínio e agora chegou a hora de nós implementarmos. Para garantirmos que tudo está funcionando nós iremos criar testes de integração. Nós não teremos testes unitários porque ali nós temos simplesmente uma implementação na camada de infraestrutura que faz a comunicação com o Elasticsearch, então não faz muito sentido nós trabalharmos em testes unitários. Nós teremos os testes de integração para garantir o correto funcionamento desse repositório. Nesta aula nós iremos trabalhar simplesmente nesse projeto de testes compartilhado aqui no nosso FC Codeflix Catalog Tests Shared.

**[00:46]** Nós iremos trabalhar mais especificamente na classe Elasticsearch Extensions porque evidentemente para que a gente consiga executar os testes é preciso que nós já tenhamos o índice criado lá no Elasticsearch e ao final desses testes é preciso que a gente também consiga excluir esse índice para garantir que os nossos testes sejam stateless. Então vamos lá, deixa eu fechar aqui para melhorar um pouco a visualização. A primeira coisa que nós teremos é a implementação do método para exclusão do índice, que é bem simples. Então nós temos aqui, por exemplo, o método deleteGeneralIndex, que nós iremos copiar e colar e nós iremos alterar o nome deste método para castMemberIndex e que nós vamos definir uma nova constante dentro dessa classe estática ElasticsearchIndex.

**[01:31]** Nós teremos agora castMember e aqui nós teremos o índice chamado castMembers. Agora vamos alterar aqui para castMember. Nós teremos a assinatura do nosso método de criação do índice que será o seguinte. Nós vamos definir aqui o método createCastMemberIndexAssim. Bom, nós já temos aqui duas implementações como exemplo, o createCategory e o createGeneral. Então nós já estamos bem treinados para a criação desses índices e nós não teremos nada de muito diferente aqui para o índice de castMember. Então tudo o que nós já usamos para a criação dos índices anteriores será utilizado para a criação desse novo índice e não teremos nada de novo.

**[02:16]** Vamos lá, primeiramente nós iremos excluir o índice, assim como nós temos aqui para o GeneralIndex, porque para que a gente consiga criar esse índice, é preciso que esse índice não exista. E para a gente garantir que esse índice não existe, nós primeiro excluímos. Inclusive nós temos aqui a chamada desse método deleteIndexAssim, opa, eu acabei alterando aqui, esse método aqui, que ele é o método mais genérico que recebe o nome do índice. Mas nós temos também aqui esses métodos que já excluem diretamente o índice específico. Então inclusive eu acho que eu vou revatorar, revatorar isso daqui para ficar um pouco mais explícito. Vamos lá, deleteGeneralIndex. Ah sim, esses métodos aqui, na verdade, eu acabei de verificar aqui que eles não são assíncronos, e nós precisamos de manter esses métodos dessa forma, sem serem assíncronos, pelo seguinte, se nós dermos uma olhada aqui onde está sendo utilizado, nós utilizamos o dispose, e esse dispose não é assíncrono.

**[03:18]** Então eu acho que nós podemos dar um rollback aqui, vamos dar um Ctrl-Z, vamos manter da mesma forma, porque dessa forma nós garantimos aqui que essa exclusão é assíncrona. Então vamos deixar assim, nós iremos, eu vou só copiar aqui, e colar aqui dentro desse novo método que eu defini, porém agora passando o nome do índice correto, que é castMember. Vamos lá, nós teremos aqui a base da criação do nosso índice, que será indices.createAssíncronos, nós passamos o nome do nosso índice. Então nós temos acesso ao seletor, e a partir desse seletor aqui, que nós iremos fazer a definição de todas as propriedades que farão parte desse índice. Vamos lá, a primeira coisa que nós iremos definir aqui é um map, então nós estamos fazendo um mapeamento desse índice, nós vamos definir aqui que a classe que vai mapear os documentos relacionados a esse índice será a classe castMemberModel.

**[04:22]** Então sempre que nós precisarmos salvar um documento do tipo castMember, ou recuperar um documento do tipo castMember, nós iremos utilizar esse model aqui como se fosse uma classe de serialização e desserialização. Vamos definir essa classe, nós ainda não criamos, mas nós vamos deixar o nome dessa classe aqui dessa forma. Beleza, nós teremos agora o nosso mapeamento, nós iremos definir aqui, e nós vamos mapear primeiro as propriedades, e essas propriedades terão uma keyword, nós teremos aqui uma propriedade do tipo keyword, vamos defini-la aqui, keyword, beleza, e essa keyword aqui será o id do nosso castMember. Então, vamos definir aqui name, nós teremos castMember, e nós teremos aqui a propriedade id.

**[05:15]** Beleza, então aqui nós estamos dizendo que nós teremos nesse índice, todos os documentos desse índice terão possivelmente um id do tipo keyword, e nós fazemos o mapeamento deste campo para essa propriedade aqui na classe castMemberModel. Beleza, agora nós vamos definir uma propriedade do tipo text, então deixa eu copiar aqui a definição dessa keyword, vai ficar um pouco mais simples, e ao invés de keyword nós teremos aqui text, e o nome será name. Porém, é interessante nós também mapearmos esse mesmo campo name para um outro campo, fazermos uma cópia deste campo, agora para um campo do tipo keyword, porque dessa forma nós conseguimos fazer busca exata, e nós conseguimos também utilizar ordenação neste campo, porque não é possível fazer ordenação em campos do tipo text.

**[06:06]** Então nós iremos aqui definir agora .fields, beleza, nós teremos aqui fs de fields, e aqui nós vamos definir agora um novo campo do tipo keyword, onde nós teremos aqui, eu vou colocar cá de keyword, e vou colocar cá de novo .name, que será o nome do campo, e nós teremos a mesma coisa aqui, tá, castMember.name, porém agora nós precisamos adicionar um sufixo a esse campo, então nós vamos colocar aqui sufixo, e vamos colocar keyword, beleza. Dessa forma, quando nós quisermos utilizar o name, porém referenciar o campo do tipo keyword, nós colocamos name.keyword. Agora nós iremos definir aqui um campo do tipo number, vamos lá, nós vamos definir aqui agora o type, porque esse type é um enum, e o enum nada mais é do que o número, tá, nós vamos colocar aqui name, na verdade eu deixei keyword, deixa eu voltar aqui para number, beleza, e agora nós teremos um campo do tipo date, que será a data de criação, tá, o created at, então deixa eu copiar aqui, inclusive, da criação do outro índice, deixa eu só alterar de categoria para castMember, e beleza, nós já temos aqui todos os campos definidos, tá, nós temos quatro campos, id, name, o name, ele é duplicado, ele é um campo do tipo text, um campo do tipo keyword, nós temos type e temos created at, e dessa forma nós finalizamos aqui os ajustes no Elasticsearch Extensions, evidentemente nós teremos esses erros de compilação aqui, porque nós ainda não criamos a classe castMemberModule.

**[07:46]** Dessa forma nós finalizamos essa aula, eu espero que você tenha gostado, nós nos vemos na nossa próxima aula.

---

← [Implementação do use case SearchCastMember](../m14-agregado-de-membro-de-elenco/f337-m14-a10-implementacao-do-use-case-searchcastmember.md) · [Fixture base para testes integrados de CastMember](../m15-gateway-de-membros-de-elenco/f337-m15-a02-fixture-base-para-testes-integrados-de-castmember.md) →
