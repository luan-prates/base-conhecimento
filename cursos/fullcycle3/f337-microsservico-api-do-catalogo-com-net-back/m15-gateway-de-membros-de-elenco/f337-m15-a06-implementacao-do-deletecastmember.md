---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Gateway de Membros de Elenco"
aula: 6
titulo: "Implementação do DeleteCastMember"
duracao: "02:54"
status: transcrita
conteudo_id: 12702
video_id: "fc61ecec-17d4-4589-9864-7acaf7220788"
temas: []
---

# Implementação do DeleteCastMember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Gateway de Membros de Elenco](f337-m15-gateway-de-membros-de-elenco.md)

← [Testes de Integração do DeleteCastMember](../m15-gateway-de-membros-de-elenco/f337-m15-a05-testes-de-integracao-do-deletecastmember.md) · [Testes de integração do SearchCastMember](../m15-gateway-de-membros-de-elenco/f337-m15-a07-testes-de-integracao-do-searchcastmember.md) →

## Transcrição

**[00:00]** Olá! Seja muito bem-vindo a mais uma aula aqui do nosso curso. E na aula de hoje nós iremos trabalhar no repositório de Cast Member, onde nós iremos implementar o método DeleteAsync. Então, vamos navegar aqui até o projeto de infra.data.es, até o repositório Cast Member Repository, e nós trabalharemos aqui nesse método DeleteAsync. Nós iremos utilizar o client do Elasticsearch, claro, iremos utilizar o DeleteAsync. Com este DeleteAsync nós podemos passar aqui qual que é o model, qual que é o tipo do documento com o qual nós estamos trabalhando. Dessa forma, o nosso client sabe que o índice com o qual nós estamos trabalhando é o índice Cast Member, porque nós temos aqui um mapeamento. Então, sempre que nós estivermos trabalhando com Cast Member Model, nós estamos falando do índice de Cast Member.

**[00:46]** E ele sabe também que o ID utilizado será o ID que vem da propriedade ID, com o nome de ID. Então, nós vamos aqui agora passar o ID do documento que nós queremos excluir, que é o ID que nós recebemos como parâmetro. E nós iremos passar também o Cancellation Token. Nós iremos repassar, na verdade, o Cancellation Token que nós estamos recebendo aqui. Esse método, ele nos entrega um response. Então, nós teremos aqui um response e ele é um método assíncrono. Então, nós iremos utilizar aqui o await. Para isso, nós vamos colocar esse método como sendo um método assíncrono. E esse response aqui, ele tem uma propriedade muito importante, que é a propriedade result, que nos diz se a operação foi realizada com sucesso ou não.

**[01:31]** No nosso caso, se o result for not found, como o próprio nome já sugere, significa que um documento com aquele ID não foi encontrado no Elasticsearch. Nesse caso, nós vamos lançar uma exceção do tipo not found exception. E nós teremos a mensagem de Error Cast Member com esse ID específico não encontrado. Nós não precisamos de manipular nenhum outro tipo de exceção ou de verificar nenhum outro result aqui, porque qualquer outra exceção, qualquer outro result diferente de um resultado de sucesso, ele será lançado como uma exceção. Então, nós não precisamos de ter essas verificações adicionais. Já para os casos do not found, não é lançada uma exceção.

**[02:19]** Aí nós precisamos, de fato, verificar o result. E agora chegou a hora de nós verificarmos se essa implementação está funcionando, rodando os testes que nós criamos lá no anterior. Então, vamos lá até Integration Tests, até Cast Member, Delete Cast Member. E nós iremos executar todos os testes dessa classe. Vamos esperar aqui que o projeto compile e que os testes sejam executados. Beleza, os dois cenários de testes que nós criamos foram executados com sucesso. Dessa forma, nós finalizamos o Delete Cast Member. Espero que você tenha gostado. Nós nos vemos na nossa próxima aula.

---

← [Testes de Integração do DeleteCastMember](../m15-gateway-de-membros-de-elenco/f337-m15-a05-testes-de-integracao-do-deletecastmember.md) · [Testes de integração do SearchCastMember](../m15-gateway-de-membros-de-elenco/f337-m15-a07-testes-de-integracao-do-searchcastmember.md) →
