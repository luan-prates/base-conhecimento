---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Agregado de Membro de Elenco"
aula: 10
titulo: "Implementação do use case SearchCastMember"
duracao: "04:09"
status: transcrita
conteudo_id: 12696
video_id: "1595e6bf-927f-4007-8967-2f0daa174c83"
temas: []
---

# Implementação do use case SearchCastMember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Agregado de Membro de Elenco](f337-m14-agregado-de-membro-de-elenco.md)

← [Testes unitários do use case SearchCastMember](../m14-agregado-de-membro-de-elenco/f337-m14-a09-testes-unitarios-do-use-case-searchcastmember.md) · [Introdução ao módulo e criação do índice de CastMember](../m15-gateway-de-membros-de-elenco/f337-m15-a01-introducao-ao-modulo-e-criacao-do-indice-de.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso, e nessa aula nós iremos criar a implementação do UseCase e SearchCastMember, para que os testes que nós criamos na aula anterior passem. Então vamos lá, vamos aqui na pasta Source, nós iremos trabalhar na camada de aplicação, UseCase, e aqui dentro nós teremos um novo diretório, deixa eu verificar se eu já tenho esse diretório ou não, então vamos criar aqui o diretório SearchCastMember, beleza, e aqui dentro nós teremos três arquivos, nós teremos primeiro o nosso input, então teremos SearchCastMember.input, nós teremos em seguida a nossa interface, a interface do UseCase, isSearchCastMember, e teremos por fim a implementação do UseCase. Para o nosso input nós seguiremos o mesmo padrão, a mesma lógica que nós seguimos aqui para o Category, nós vamos estender de SearchListInput, e vamos implementar a Request de SearchListOutput, então vamos copiar aqui essa implementação, beleza, vamos fazer a substituição de Category por CastMember, ReplaceAll, beleza, vamos importar aqui todos os nossos Usings, e nós temos tudo importado, tudo certinho, não precisamos alterar mais nada, né, deixa eu só ajustar aqui a formatação, beleza, eles estão dando erro assim, porque eu tenho uma chave adicional aqui, um FechaChaves adicional, né, vamos agora até a nossa interface, e aqui dentro nós teremos um IRequestHandler, nós teremos aqui o nosso input, SearchCastMember.input, e aqui nós vamos ter o retorno que será

**[01:41]** o SearchListOutput de CastMemberModelOutput, vamos importar os Usings, perfeito, e agora de fato nós podemos implementar o nosso UseCase, SearchCastMember, vamos utilizar aqui o próprio Hardware para nos ajudar com esse, quase natural, né, do nosso método, nós teremos evidentemente o nosso repositório, então vamos lá, ICastMemberRepository, nós iremos chamar somente Repository, nós vamos inicializar esse campo no construtor, e aqui nós teremos de fato a nossa implementação, e claro, nós podemos obter ajuda aqui da nossa implementação do SearchCategory, já que é exatamente a mesma coisa, vamos aqui colocar, vamos substituir tudo que é Category por CastMember, beleza, vamos verificar aqui que nós temos um erro, porque eu não coloquei o Async na assinatura do método, e nós já podemos ver que não há nenhum erro de compilação, nós temos o retorno correto, nós temos a chamada do nosso repositório de CastMember, e assim por diante, então eu acho que já deve estar tudo funcionando, para verificar, para garantir que nós implementamos corretamente, vamos navegar até os nossos testes, e aqui dentro de Application nós temos o nosso SearchCastMember, primeiro nós vamos olhar a nossa ficha, o SearchCastMember-Fisher, vamos importar os usings que nós precisamos, perfeito, vamos até também a implementação do nosso teste, precisamos importar aqui os usings do Fluent Assertions, e agora já não existe mais nenhum erro de compilação na nossa aplicação, portanto podemos executar esse teste, coloquei aqui para rodar, vamos aguardar alguns segundos, é bem rápido,

**[03:23]** temos um erro, e claro, nós temos esse erro, porque eu esqueci de colocar a collection a qual esses testes pertencem, então nós teremos aqui NameOf, e teremos aqui o nome da nossa ficha para referenciar a collection definition que nós criamos, então vamos aqui rodar novamente os testes, e agora sim nós não temos nenhum erro, e com isso nós finalizamos toda a implementação na camada de aplicação ao que se refere a entidade de Cast Member, então na camada de aplicação já está tudo pronto, nós vamos começar a trabalhar agora na camada de infraestrutura a partir do próximo módulo, eu espero que você esteja gostando, e nós nos vemos na nossa próxima aula.

---

← [Testes unitários do use case SearchCastMember](../m14-agregado-de-membro-de-elenco/f337-m14-a09-testes-unitarios-do-use-case-searchcastmember.md) · [Introdução ao módulo e criação do índice de CastMember](../m15-gateway-de-membros-de-elenco/f337-m15-a01-introducao-ao-modulo-e-criacao-do-indice-de.md) →
