---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Agregado de Membro de Elenco"
aula: 6
titulo: "Implementação do use case SaveCastMember"
duracao: "06:38"
status: transcrita
conteudo_id: 12692
video_id: "ce2cc18d-ba04-4711-b050-79c3784b02ac"
temas: []
---

# Implementação do use case SaveCastMember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Agregado de Membro de Elenco](f337-m14-agregado-de-membro-de-elenco.md)

← [Testes unitários do use case SaveCastMember](../m14-agregado-de-membro-de-elenco/f337-m14-a05-testes-unitarios-do-use-case-savecastmember.md) · [Testes unitários do use case DeleteCastMember](../m14-agregado-de-membro-de-elenco/f337-m14-a07-testes-unitarios-do-use-case-deletecastmember.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso. E agora nós iremos criar o nosso use case, o use case SaveCastMember. Então, vamos aqui na nossa camada de aplicação, vamos até a pasta use case, aqui dentro nós criaremos um novo diretório, o diretório CastMember. Já temos um diretório com esse nome, então vamos navegar aqui até o Explorer, vamos excluir esse diretório CastMember, beleza. Vamos criá-lo aqui novamente dentro da nossa solução, CastMember. Aqui dentro nós teremos um diretório common, assim como nós tivemos para a categoria, então vamos colocar aqui common e teremos agora SaveCastMember, por enquanto. Então, vamos definir aqui SaveCastMember, os demais nós criamos depois. Aqui em common nós vamos colocar o output, né, porque essa classe, ela será uma classe utilizada por todos os demais use cases, então vamos criar aqui Save, melhor dizendo, né, CastMember, Model, Output, não podemos colocar o Save, porque não é específico do Save. E aqui nós teremos todas as propriedades que nós definimos para a nossa entidade, então nós teremos o ID, o nome, o tipo e a data de criação. Vamos, claro, definir um construtor para esse cara, para facilitar a instanciação. E aqui nós teremos um método estático, que também vai nos ajudar, que ele vai retornar uma própria instância de CastMember, Model, Output, e ele se chamará FromCastMember. Então, dessa forma, quando nós enviarmos um CastMember, uma entidade CastMember aqui para esse método, nós iremos instanciar um novo

**[01:44]** CastMember, Model, Output. Então, vamos criar aqui um new, onde nós passamos o ID, o nome, o tipo e a data de criação. Então, beleza, já definido, deixa eu só ajustar a orientação aqui no formato que me agrada um pouquinho mais, e nós já temos definido o nosso Model, Output. Agora, aqui dentro de SaveCastMember, nós teremos quatro arquivos, né, nós teremos aqui primeiro o nosso Input, então vamos definir aqui SaveCastMemberInput, nós vamos definir aqui também a nossa interface, que será ISaveCastMember, beleza, e nós teremos somente mais um arquivo, então na verdade são três arquivos, tá, que será o arquivo de fato do UseCase. O quarto arquivo é o arquivo que nós colocamos aqui em Common, que é o Output comum de todos os UseCases. Então, nós teremos agora o SaveCastMember, que será de fato a implementação do nosso UseCase, isso aí eu acho que é o mesmo padrão que nós temos seguido para os demais UseCases.

**[02:54]** Primeiramente, vamos definir o nosso Input, vamos colocar aqui as mesmas propriedades que nós colocamos no nosso Output, tá, então nós vamos definir todas elas e também o construtor, vamos importar aqui o Using do CastMemberType e vamos criar também um método auxiliar, só que esse método ele vai retornar no CastMember, ele não será um método estático, porque uma vez que nós temos o Input, é de nosso interesse criar um objeto, uma entidade a partir desse Input, é por isso que nós teremos esse método aqui, a única coisa que nós faremos é instanciar um novo CastMember, passando id, name, type e data de criação, createdAt, beleza, aqui claro, nós não podemos esquecer de que esse cara ele é um IRequest do Mediator e esse Request aqui ele pertence a um UseCase, onde o Output é um CastMemberModelOutput, perfeito, eu acho que nós não temos nenhum erro aqui nessa classe, agora nós podemos já criar, definir aqui a nossa interface, a nossa interface na verdade ela é um IRequest do Mediator também, na verdade um IRequestHandler, onde o Input é a classe que nós acabamos de criar, CastMemberInput e o Output é CastMemberModelOutput, beleza, já definido aqui a nossa interface e agora basta nós implementarmos o UseCase, nós teremos aqui uma implementação do ISaveCastMember, nós vamos precisar evidentemente do nosso repositório, então nós teremos aqui CastMemberRepository,

**[04:39]** que nós chamaremos só de repositório, vamos inicializar aqui esse repositório no nosso construtor, vamos utilizar o Rider para nos ajudar aqui com a definição do método Handle e que dentro teremos a implementação, em primeiro lugar nós vamos obter aqui o nosso CastMember, chamando o Request .toCastMember, beleza, nesse momento se o nosso Request é inválido, nós já teremos uma exceção sendo lançado, então não é preciso nós tratarmos nada aqui, nós fazemos nenhum tipo de validação, e agora que nós temos o CastMember, nós podemos simplesmente chamar o repositório, então Repository, claro que nós precisamos deixar esse método aqui assíncrono, então vamos colocar Assync, Repository.SaveAssync, passando o CastMember e passando o nosso CancelationToken, e agora por fim nós precisamos simplesmente retornar o nosso CastMemberModelOutput, FromCastMember e passar o CastMember que foi criado, e agora nós não temos nenhum erro aqui no nosso SaveCastMember, e com isso aparentemente nós finalizamos a definição do nosso UseCase, e vamos até os nossos testes, verificar porque que nós temos erro de compilação aqui, vamos aqui até o nosso SaveCastMember, vamos primeiro até a nossa Feature, claro, nós precisamos importar as namespaces, tudo certo agora, vamos até a nossa classe de testes, e aqui nós não havíamos importado a namespace relativa ao ClassSertions, e agora sim, nós já não temos mais nenhum erro, claro que nós precisamos validar se os nossos testes estão passando, então vamos colocar aqui

**[06:20]** para rodar, esses testes eles executam bem rápido, são testes unitários, e aqui está, nós temos todos os testes passando com sucesso, e dessa forma nós já finalizamos a implementação do SaveCastMember, e na próxima aula nós vamos começar a trabalhar com o DeleteCastMember, espero você lá!

---

← [Testes unitários do use case SaveCastMember](../m14-agregado-de-membro-de-elenco/f337-m14-a05-testes-unitarios-do-use-case-savecastmember.md) · [Testes unitários do use case DeleteCastMember](../m14-agregado-de-membro-de-elenco/f337-m14-a07-testes-unitarios-do-use-case-deletecastmember.md) →
