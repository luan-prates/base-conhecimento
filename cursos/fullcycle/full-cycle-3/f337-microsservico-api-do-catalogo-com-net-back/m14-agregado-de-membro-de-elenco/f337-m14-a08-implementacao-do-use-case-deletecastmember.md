---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Agregado de Membro de Elenco"
aula: 8
titulo: "Implementação do use case DeleteCastMember"
duracao: "03:23"
status: transcrita
conteudo_id: 12694
video_id: "6ab1005d-2b3a-4054-97c2-ff31005ae2ee"
temas: []
---

# Implementação do use case DeleteCastMember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Agregado de Membro de Elenco](f337-m14-agregado-de-membro-de-elenco.md)

← [Testes unitários do use case DeleteCastMember](../m14-agregado-de-membro-de-elenco/f337-m14-a07-testes-unitarios-do-use-case-deletecastmember.md) · [Testes unitários do use case SearchCastMember](../m14-agregado-de-membro-de-elenco/f337-m14-a09-testes-unitarios-do-use-case-searchcastmember.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso, e na aula de hoje nós iremos criar a implementação do Use Case Delete Cast Member. Eu já estou aqui com o projeto de aplicação aberto. Na pasta Cast Member nós iremos adicionar um novo diretório, que será o diretório Delete Cast Member, beleza? E nós teremos aqui dentro primeiro o nosso input, então nós teremos Delete Cast Member Input. Nós teremos também a interface do nosso Use Case, que será iDeleteCastMember, e nós teremos agora por fim a implementação do Use Case, que será simplesmente Delete Cast Member. Beleza, aqui no nosso input nós teremos o seguinte, nós teremos um ID do tipo Guide, com o private e o set, podemos deixar aqui esse set como sendo privado, beleza?

**[00:48]** Ou até sem set nenhum, mas eu vou deixar aqui com esse set, nós iremos gerar um construtor para instanciar aqui essa classe, e nós queremos que Delete Cast Member implemente um IRequest lá do mediator, então IRequest, nós não precisamos definir um output, porque esse Use Case aqui não terá um output, então será simplesmente IRequest, nós vamos navegar agora até a nossa interface, essa interface ela vai precisar implementar IRequestHandler, onde nós vamos informar o input, que é DeleteCastMemberInput. E agora por fim nós precisamos trabalhar na nossa implementação de fato, nós vamos implementar aqui iDeleteCastMember, nós vamos implementar o mess do handle, nós sabemos claro que nós vamos precisar de uma instância do nosso repositório, nós vamos precisar de um iCastMemberRepository, nós vamos chamar aqui só de Repository, e nós vamos criar um construtor para inicializar esse repositório, beleza, temos aqui um método handle, que é extremamente simples, primeiro nós vamos fazer com que esse método seja um método assíncrono, e agora nós teremos uma chamada assíncrona, por isso eu terei aqui um await, e essa chamada é no nosso repositório, deleteAssync, passando o Request.id, e passando claro o CancellationToken, e simples assim, nós já temos o nosso DeleteCastMember, para verificar se tudo está funcionando, basta nós executarmos o teste que nós criamos na aula anterior, então vamos navegar aqui até o DeleteCastMember, nós precisamos importar

**[02:32]** aqui, ah sim, nós precisamos utilizar esse alias também para o nosso DeleteCastMemberInput, beleza, e agora nós vamos executar essa classe, executar os testes dessa classe, que na verdade é somente um, nós temos somente um caso de teste, nós temos um erro, vamos verificar aqui o seguinte, ah sim, claro, eu esqueci de colocar a nossa Collection, então nós precisamos informar que essa classe pertence a Collection com o nome CastMemberUseCaseTestFeature, beleza, agora vamos executar novamente, verificar se agora funciona, e agora sim, o nosso cenário de teste foi executado com sucesso, e dessa forma nós finalizamos o DeleteCastMember, como eu disse, um UseCase muito simples, eu espero que você tenha gostado, e nós nos vemos na nossa próxima aula.

---

← [Testes unitários do use case DeleteCastMember](../m14-agregado-de-membro-de-elenco/f337-m14-a07-testes-unitarios-do-use-case-deletecastmember.md) · [Testes unitários do use case SearchCastMember](../m14-agregado-de-membro-de-elenco/f337-m14-a09-testes-unitarios-do-use-case-searchcastmember.md) →
