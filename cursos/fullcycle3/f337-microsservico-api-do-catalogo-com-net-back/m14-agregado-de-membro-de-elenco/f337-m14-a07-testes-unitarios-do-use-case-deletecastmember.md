---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Agregado de Membro de Elenco"
aula: 7
titulo: "Testes unitários do use case DeleteCastMember"
duracao: "02:56"
status: transcrita
conteudo_id: 12693
video_id: "322d034a-1b90-42b6-a8a8-d0c4e3722adb"
temas: []
---

# Testes unitários do use case DeleteCastMember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Agregado de Membro de Elenco](f337-m14-agregado-de-membro-de-elenco.md)

← [Implementação do use case SaveCastMember](../m14-agregado-de-membro-de-elenco/f337-m14-a06-implementacao-do-use-case-savecastmember.md) · [Implementação do use case DeleteCastMember](../m14-agregado-de-membro-de-elenco/f337-m14-a08-implementacao-do-use-case-deletecastmember.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso. E na aula de hoje nós iremos criar os testes unitários para o Use Case e Delete Cast Member. Na verdade, é o Use Case mais simples que nós temos, né? Para cada um dos agregados, quando nós falamos de CRUD, Create, Create Update e Delete, a parte Delete é sempre a mais simples para o cenário que nós temos aqui nessa aplicação. Nós vamos simplesmente receber o ID da nossa entidade e nós vamos enviar esse ID para o repositório para que ele seja excluído, né? Para que o documento relacionado a esse ID seja excluído no Analytics Search. Vamos lá, nós teremos então na verdade somente um único cenário de teste, uma vez que não temos validações, não temos nada do tipo, tá? Se nós recebermos um ID inválido, na verdade uma informação que não é um guide, nós teremos uma exceção aqui do próprio .NET no momento da desserialização do request, tá?

**[00:53]** Então nós não teremos nenhuma validação, será bem simples. Vamos adicionar aqui o diretório DeleteCastMember, nós teremos aqui agora a classe DeleteCastMemberUseCaseTeste. Não precisamos de uma feature específica para essa classe de teste, né? Para esse Use Case, nós teremos simplesmente essa classe aqui, esse arquivo que nós acabamos de criar, vamos utilizar aqui o DeleteCategory como uma base, já que o teste será bem semelhante. Nós teremos um único cenário, como eu já disse, a única coisa que nós precisamos fazer é obter um mock do nosso repositório, instanciar o Use Case passando esse repositório como uma dependência, criar o input com um ID aleatório, chamar o Use Case e verificar se o repositório foi chamado corretamente.

**[01:43]** Então, bem simples. Vamos copiar aqui toda a definição dessa classe, nós vamos colar aqui, vamos fazer aquela substituição que nós já estamos acostumados, Category per Cast Member, beleza. Aqui a nossa feature, ela na verdade se chama Cast Member Use Case Test Feature, vamos importar, beleza. Deixa eu ajustar aqui essa propriedade privada, vamos ajustar o nome do construtor e aqui nós vamos precisar, evidentemente, criar um alias. Então, vamos aqui colocar um using, é igual a FC, CodeFlix, Catalog, Application, Use Case, Cast Member e Delete Cast Member, que vai ser a namespace onde nós vamos colocar o nosso Use Case. Beleza? Já temos aqui a definição, temos o nosso Delete Cast Member Input e eu acho que é só isso, tá?

**[02:29]** Nós verificamos se o Delete Async foi invocado uma vez, utilizando esse Input.id, e alguns você leia um token qualquer. Nós temos aqui a nossa trait corretamente definida, então é isso, acho que nós não precisamos alterar mais nada nesse teste, dessa forma nós finalizamos os nossos testes unitários para esse Use Case e na próxima aula nós iremos implementar o Use Case. Eu espero que você esteja gostando, nós nos vemos na nossa próxima aula.

---

← [Implementação do use case SaveCastMember](../m14-agregado-de-membro-de-elenco/f337-m14-a06-implementacao-do-use-case-savecastmember.md) · [Implementação do use case DeleteCastMember](../m14-agregado-de-membro-de-elenco/f337-m14-a08-implementacao-do-use-case-deletecastmember.md) →
