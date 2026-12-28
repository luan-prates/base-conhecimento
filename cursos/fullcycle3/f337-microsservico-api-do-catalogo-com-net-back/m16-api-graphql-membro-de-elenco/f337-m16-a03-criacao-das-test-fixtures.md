---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Api GraphQL - Membro de Elenco"
aula: 3
titulo: "Criação das Test Fixtures"
duracao: "05:45"
status: transcrita
conteudo_id: 12707
video_id: "f6321c5d-5854-4d6c-b621-bbaad6e9430b"
temas: []
---

# Criação das Test Fixtures

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Api GraphQL - Membro de Elenco](f337-m16-api-graphql-membro-de-elenco.md)

← [Atualização do Schema no projeto de testes e2e](../m16-api-graphql-membro-de-elenco/f337-m16-a02-atualizacao-do-schema-no-projeto-de-testes-e2e.md) · [Criação do arquivo SearchCastMember.graphql para testes](../m16-api-graphql-membro-de-elenco/f337-m16-a04-criacao-do-arquivo-searchcastmember-graphql-para.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso, e nessa aula nós iremos criar as features que serão base para os nossos testes que vamos auxiliar na criação dos nossos testes end-to-end. Aqui no projeto de testes end-to-end, nós temos uma pasta base e aqui dentro nós temos uma pasta feature. Nessa pasta, como o próprio nome sugere, nós temos as features que são base para todas as outras features que nós criamos aqui nos nossos testes, então nós temos testes tanto para os nossos consumidores como para as nossas APIs GraphQL, beleza? Então, aqui nós temos que colocar as features que elas vão ser compartilhadas tanto para os consumidores como para a nossa API GraphQL, os testes da nossa API GraphQL dos consumidores, certo? Essas classes são bem simples, nós temos basicamente aqui a subida da nossa aplicação através de um Custom Web Application Factory, beleza? Então, nós vamos duplicar essa classe aqui de Category-Test-Feature-Base para que a gente crie uma CastMember-Test-Feature-Base, beleza? Então, vamos lá, eu vou copiar aqui, vou colar e eu vou agora dar o nome de CastMember-Test-Feature-Base. Vamos ajustar aqui, vamos fazer aquela substituição, né, para facilitar, CTRL-H e tudo que for categoria agora será CastMember. Vamos dar um Replace All, vamos edificar por categorias no plural, com letra minúscula e categoria no singular com letra minúscula, não temos nenhuma ocorrência e beleza, já temos aqui todos os métodos que nós precisamos, certo?

**[01:41]** Agora nós iremos partir para a pasta GraphQL, onde nós iremos criar um novo diretório aqui dentro, que será o diretório CastMembers. E aqui dentro, bom, vamos dar uma olhada aqui em Categories, né? Em Categories nós temos primeiro a pasta Common, que possui uma feature relacionada à categoria especificamente para as APIs GraphQL relacionadas à categoria. E aqui nós temos simplesmente a obtenção do nosso GraphQL Client. Então, é uma feature bem simples mesmo. Essa feature, ela é base para todas as outras features, tanto para o SaveCategoryTestFeature, como para o SearchCategory. O DeleteCategory já usa diretamente essa feature, tá? A diferença que nós teremos para o CastMember é que agora nós teremos um único endpoint relacionado a CastMember, que é só o endpoint de Search. Então, nós não precisamos aqui dessa pasta Common e de uma feature Common para CastMembers. Então, nós iremos simplesmente criar a nossa SearchCategoryTestFeature com esses dois métodos também. Um método para obter uma lista de CastMembers, no nosso caso, e um outro método para fazer o clone de uma lista de CastMembers, mas de acordo com alguns parâmetros de ordenação, beleza? E nós teremos essa feature com esses dois métodos e também com essa propriedade GraphQL Client aqui sendo setada no construtor, tá? Então, vamos lá. Nós vamos adicionar uma nova pasta aqui dentro de CastMember, que será a pasta SearchCastMember, beleza? E aqui dentro nós teremos os nossos dois arquivos, né? As nossas duas classes.

**[03:20]** Nós teremos aqui, primeiramente, SearchCastMemberTest e, depois, SearchCastMemberTextFeature, beleza? Vamos primeiro colocar a lógica aqui do CategoryTestFeature, né? Onde nós teremos essa parte aqui. Então, nós vamos aqui substituir, beleza? Vamos ajustar o nome para SearchCastMemberTestFeature, né? O nome do nosso construtor. E aqui, ao invés de CategoryTestFeature, nós teremos CastMemberTestFeatureBase. Perfeito. Já temos aqui o nosso GraphQL Client e agora nós teremos também a lógica do SearchCategoryTestFeature. Eu vou copiar, inclusive, a CollectionDefinition.

**[04:05]** Vamos substituir aqui. Ótimo. E agora vamos substituir as ocorrências de Category por CastMember. Deixa eu verificar aqui. Na verdade, eu substituí de forma incorreta. Estava faltando o Y. Agora sim, Category por CastMember, beleza? Nós temos algumas palavras também no plural. Então, Categories por CastMembers. Categories com a letra minúscula. Substituindo por CastMembers com a letra minúscula. E eu acho que é só isso, né? Ah, temos aqui Categories com a letra maiúscula também. Então, vamos substituir tudo. E agora sim. Agora eu acho que nós já temos tudo ajustado. Acabou que nós ajustamos aqui o CategoryNames. Então, vamos ajustar na mão CastMemberNames. Vamos ajustar aqui dentro. Vamos importar os Usings que nós importamos. Aqui nós vamos precisar de um alias para esse Repository e DTOs aqui.

**[04:59]** Então, vamos dar um UsingRepository e DTOs. É igual a FC CodeFlixCatalog, nós estamos aqui em Domain, Repositories e DTOs. Ótimo. E agora, aparentemente, nós já não temos nenhum erro, né? Já temos aqui as implementações no nosso DataGenerator. Temos a nossa CollectionDefinition aqui, corretamente. Bom, e é isso, né? Então, para CastMember, em termos de Feature, é isso. Na próxima aula, nós começaremos, de fato, com a implementação dos testes. Nós vamos precisar, agora, criar um novo arquivo GraphQL, com a operação que nós precisamos invocar quando nós estivermos testando o SearchCastMember, mas nós veremos isso nas próximas aulas. Eu espero que você esteja gostando. Vejo você lá!

---

← [Atualização do Schema no projeto de testes e2e](../m16-api-graphql-membro-de-elenco/f337-m16-a02-atualizacao-do-schema-no-projeto-de-testes-e2e.md) · [Criação do arquivo SearchCastMember.graphql para testes](../m16-api-graphql-membro-de-elenco/f337-m16-a04-criacao-do-arquivo-searchcastmember-graphql-para.md) →
