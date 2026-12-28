---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "CDC event processor"
aula: 5
titulo: "Implementação dos subscribers de adicionar e remover do grupo de subscribers"
duracao: "18:15"
status: transcrita
conteudo_id: 13450
video_id: "5f762b49-f5ba-4dc6-a185-eed3345cb1cb"
temas: []
---

# Implementação dos subscribers de adicionar e remover do grupo de subscribers

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [CDC event processor](f335-m20-cdc-event-processor.md)

← [Testes e implementação do observer de domainevents](../m20-cdc-event-processor/f335-m20-a04-testes-e-implementacao-do-observer-de-domainevents.md)

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, fizemos o nosso Obediator, fizemos o nosso Observer, agora a gente tem que fazer as implementações reais. Então eu vou criar um package aqui dentro de Observer, chamado Domain Events. Opa, criei uma classe inteira. Vou criar um package, Domain Events. Ou no singular mesmo, domain event e a gente vai ter dois subscribers aqui. Então o primeiro deles é o addToGroupSubscriber e ele implementa então o subscriber de domen event. subscription subscription created o ev instance of subscription renewed a gente vai processar esse cara e aí a gente precisa aqui, ele vai ser um component ele vai injetar beleza object.requiresNoMove

**[01:47]** final então ele vai cair aqui e aí a gente pode até fazer aquilo que a gente já sabe, né? então, aqui a gente precisa ter um a gente pode fazer esse aqui fora, não tem problema record add to group ter um... a gente pode selecionar aqui fora, não tem problema, record addToGroupInput que precisa de accountId, subscriptionId e groupId, então string accountid e string groupid e aí como esse cara recebe dois eventos, a gente pode até criar um construtor para ele, add to group recebendo o subscription created e retorna giz s.accountid return return type papapá ah, ficou diferente beleza, e o mesmo para o subscription renew it, bacana, e o group id a gente vai precisar injetar aqui

**[03:28]** então private final string é subs subscribers group e esse cara acho que a gente ainda não configurou ele né. Então deixa eu ver aqui ó, nosso properties. Subs... Group ID... Não, não é isso. Então ó, vou até configurar aqui ó. Key Cloak. Subscribers. Group. é... keycloak subscribers group id e ai se eu não me engano, deixa eu ver se eu já tenho lá no no keycloak, groups opa, perdi a sessão admin, admin, groups a gente não tem, então eu vou criar um group catalogo subscribers de mim grupo a gente não tem não vou criar um grupo catálogo os caras clientes catálogo subscrever se eu vou copiar que hoje dele a da url e esse vai estar aqui então que com que subscreveres do pg e coco e pro e pouco keycloakproperts keycloakproperts keycloakproperts keycloakproperts subscribers group id getter setter bacana e até ele que a gente pode injetar aqui na verdade keycloakproperts keycloakproperts keyCloakProperties keyCloakProperties requiresNoNull.subscribersGroupId

**[05:12]** então, agora a gente tem ele aqui, então a gente só string newPID string.invade E aqui basicamente é, em igual a nulo if isv instance of instance of subscription created sc in igual a new edit-to-group-id e ai se não se for subscription-renewed ali também, beleza else return e ai basicamente diz .editgroup.execute in implement editgroup.input e show de bola. E aí lá lembra que a gente configurou os publishers então lá no nosso web server config a gente tem um publisher aqui publisher a gente tem um publisher aqui, publisher, a gente pode chamar publisher.registry, esse carinha aqui e aí por fim, ó, falta um que é o remove, né?

**[07:12]** então, ó, remove from group subscriber que é basicamente aqui, remove from group remove from group remove from group aqui também, remove, remove, remove a gente está esperando aqui o concealed subscription concealed é o concealed mesmo? deixa eu ver aqui, peraí Deixa eu ver aqui, peraí Subscription Canceled, é isso mesmo, ah, faltou public Aqui, ó, public Então, subscription cancelled E aí aqui é remove from group input subscription cancele qualquer coisa é o return e aí remove from group aqui e aí esse cara a gente também já consegue adicionar lá no nosso web server.

**[08:51]** Publisher.register remove from root. Show de bola, hein? Agora a gente também já tem de operacional esse aqui já está operacional então se a gente for lá no nosso CDC vou até colocar aqui vamos rodar nossa aplicação de novo então vamos ver como é que está bom, aplicação de pé a gente deixa eu dar uma olhada no banco porque eu acho que a gente tem até esses eventos antigos aqui vou até deletar porque a gente não está interessado neles deixa eu vercrito a gente tem uma conta que tem subscritos em um é subscrito aqui aí de só que está como cancelado então vamos fazer vamos fazer uma nova essa conta que faz com a gente criou caiu em então vou usar ela, vou lá em create subscription tem que logar com ele cadê o kio rain, fazer o login com ele aqui 123 beleza logamos com kioign. A gente até pode ver. J W T I O.

**[10:27]** A gente até pode ver o J W T I O. Se está completo. Account ID. Está certo. Então. Vou criar a Subscription com ele. Criar. Já recebemos um evento aqui. Só que a gente não tem. Não temos. Lembra que eu falei Que ia deixar o breakpoint aqui funcionando Ó como vem do MySQL Do MySQL já vem certinho Então ele já é um object node Não tem problema, lembra? Que eu expliquei em uma das aulas, ó É, add in user to group User added to group Então, ó Já funcionou o nosso add to group expliquei uma das aulas o é de um outro grupo e user é de truque o grupo então já funcionou nosso é de grupo já caiu nosso jeito já processou se a gente for dar uma olhada no grupo o suprime bus é de se dar um refresh aqui no grupo indy subgroupupo não pretende grupos não lembra olá quem já tá aqui rapaziada e aí a gente dá um refresh time freio vamos fazer o seguinte eu vou colocar o debate agora pra 13 já passou faz tempo. A gente está no minuto par, se tentar cobrar, fazer o charge, ele vai dar certo. Então, cadê o charge?

**[11:53]** Ele vai dar certo. Vou esperar dar ímpar para a gente ver removendo do grupo, porque ele vai dar como subscripción cancelada, já que já passou do prazo de retentativas. Então, esperar virar aqui para a impor para a gente dar uma olhada aqui funcionando. Então, esses foram os últimos logs, ainda já virou impor, ainda não, falta quanto tempo para virar impor. Deixa eu até dar uma limpada no log, esse log aqui é escrotão. Ah, é porque ainda está como debug. Uma coisa que a gente pode fazer é tirar isso, né? Deixa eu ver aqui, ó. Debug, não. Warning. Aí a gente deixa só o nosso log. Então eu vou subir a aplicação de novo. Enquanto isso, enquanto vira o minuto ali, né? Beleza, subi na aplicação de novo. Ah, eu acho que...

**[12:43]** eu acho que bom, já está ímpar ele ainda não entrou não fez o rebalance correto aqui, mas não tem problema eu acho então vamos tentar cobrar ele, opa, deu problema ah, claro, eu esqueci de fazer a alteração do do billing address então vamos lá fazer a atualização aqui do billing address setei o billing address agora sim, vamos tentar cobrar e not enough funds foi pra concealed e a gente já removeu, removing user from group que cascarice beleza, user removed to group, não é o time-info? Beleza, user removed to group, não, é from group, removing user. E aí se a gente for ver aqui, foi para concealed também, e se a gente dar um refresh aqui nesse group, e foi em members, ele já não está mais aqui. Então, já está funcionando perfeitamente, né?

**[13:50]** funcionando perfeitamente. Aqui a gente pode mudar para root warning, esse do security também warning e só o nosso package com .fullcycle, só o nosso package a gente pode deixar como debug mas já vimos que está funcionando perfeitamente, aqui no remove redentity provider removing user from group from from, aonde mais está errado from user removed from group e show de bola, temos tudo funcionando. Agora o que eu recomendo fazer? Claro, faço testes aqui dos nossos subscribers, faço uns testes unitários aqui deles, mas a gente já tem tudo funcionando. Eu vou fazer o seguinte agora.

**[14:46]** Como eu acabei mexendo em algumas coisas, eu vou pausar tudo para rodar todos os testes de novo. Vou rodar aqui todos os nossos testes para garantir que está tudo funcionando. Mas é isso. Finalizamos o nosso subscription service. Pelo menos a nossa regra de negócio, por assim dizer, se eu não me engano. Vou dar uma olhada aqui se faltou alguma coisa, mas eu acho que era isso mesmo. Vamos ver o que faltou aqui. um actual cdc events e esse aqui o que que quebrou ah tá, faltou private update bdinfo e esse aqui o que ele...

**[15:50]** Deixa eu só... Vou dar todos os testes no ModBlog pra ver. Esperar cair aqui pra ver o que ele tá dando problema. Subscription... Admin List Topics... Tá, já vejo isso, peraí. Será que é o auto create ali? Auto create?

**[16:40]** Aqui tá falso. Deixa eu ver como é que tá nos outros. Tá falso também. É. Vamos ter que dar uma olhadinha nesse teste. Opa, tem outras coisas quebrando aqui também hein humm... o que que tá quebrando? A data? ah pera aí deixa eu só ver se... tem uma coisa importante pra gente fazer aqui nos testes, o abstract test ah não, já estamos aqui com o timeZoneSetup, setando para o TC do nada instant.parse expected, atual .parse expected atual Será que esse cara aqui...

**[17:51]** Bom, vou fazer o seguinte. Como a aula já está com bastante tempo, eu vou finalizar essa aula por aqui. Já estamos com os nossos listeners funcionando perfeitamente, os nossos observables, observers reagindo aos eventos perfeitamente na próxima aula eu vejo aqui o que está acontecendo com esse teste que do nada decidiram quebrar então é isso, vejo vocês na próxima aula

---

← [Testes e implementação do observer de domainevents](../m20-cdc-event-processor/f335-m20-a04-testes-e-implementacao-do-observer-de-domainevents.md)
