---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Video domain events"
aula: 10
titulo: "Testes unitários de domain events no domínio de video"
duracao: "08:03"
status: transcrita
conteudo_id: 10202
video_id: "f1916b3f-ca65-4662-ab56-04137ceba1ed"
temas: []
---

# Testes unitários de domain events no domínio de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Video domain events](f330-m27-video-domain-events.md)

← [Testes unitários de domain events na classe entity](../m27-video-domain-events/f330-m27-a09-testes-unitarios-de-domain-events-na-classe-entity.md) · [Despachando domain events no videogateway com a facade eventservice](../m27-video-domain-events/f330-m27-a11-despachando-domain-events-no-videogateway-com-a.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer os testes unitários do Domain Event, do nosso vídeo-domain. Então, bora lá. Vamos abrir aqui o vídeo-teste. A gente já tem alguns bons testes aqui. E a gente já pode adicionar alguns assertions aqui. Então, por exemplo, esse aqui. O new video, ele não recebe domain events, ele passa nulo. Então, a gente pode fazer uma verificação aqui. De assert true, get domain events.exempt.

**[00:48]** Então, a gente vai verificar que passando nulo ele vai instanciar o domain events como vazio. Então aqui, ele faz a instância do vídeo. Depois ele faz o clone. Aqui no clone ele já passa os domain events do vídeo anterior. E aí vai assim por diante. Então, vamos fazer aqui nesse cara já um teste que é expected events. E aí a gente vai criar aqui um list.off new videoMediaCreated passando duas strings qualquer.

**[01:40]** Então, id e file. E aí a gente vai registrar aqui esse cara em vídeo.registerEvent. Vamos colocar esse cara aqui, finalVar expectedEvent igual a isso aqui. E a gente, na verdade, nem precisa desse cara aqui. Vamos usar isso aqui direto. Vamos registrar este evento. E aí, a gente vai aqui, assertEquals. Vamos criar aqui.

**[02:34]** expectedEvent.expectEventCount 1. Então, a gente duplicou. Cadê que a gente duplicou? AssertEquals aqui, expectedEventCount. Aí aqui, domainEvents.getDomainEvents.size. E aí, expectedEvents.actualVideo.getDomainEvents.get0. Igual a esse carinha aqui. Beleza. E aí, agora a gente pode... deixa eu pensar qual que era o outro.

**[03:24]** Ah tá, o outro é o método que eu acho que a gente não tem teste aqui, né? É o outro if, mas passando todos os parâmetros. Então, vamos adicionar esse cara. Cadê o update? 1.7 Aqui ó, vamos copiar esse cara aqui. Vamos lá embaixo e colar ele. Então, givenValidVideo when calls if shouldCreateWithoutEvent Ou seja, quando a gente chamar o if com todos os parâmetros, ele vai criar uma lista vazia, porque ele não vai copiar esses caras.

**[04:27]** Então, mesmo aqui, na verdade é o seguinte, a gente nem precisa definir o vídeo com esse cara. A gente pode fazer a instância aqui direto. Ou melhor, vamos pegar isso aqui tudo, o if. Vamos ver o que tá faltando. Eu acho que falta um monte de coisa. Então, id, title, vamos colocar pra abrir a direita e a gente verifica aqui. Então, id. Beleza. Video.id.unique id.title.description.ano.duration OpenPublishedRating Aí, ok. Então, vamos colocar aqui id.utils.

**[05:18]** Opa, id.utils não. Instância.utils. Instância.utils de novo. Aí precisa de banner. Esses caras a gente pode colocar tudo nulo. Beleza. E aí a gente verifica aqui apenas que a search.null.getDomainEvents. Que é basicamente o que a gente coloca aqui nulo, mas ele vai ser uma lista vazia e não nula. Então, vamos rodar todos os nossos testes. O que a gente fez foi, no teste de instanciar a partir do zero, o newVideo, ele passa como nulo.

**[06:06]** A gente verifica que ele já tá retornando uma lista vazia. Então, ao invés de instanciar como nulo, ele instanciou como uma lista vazia. No update, a gente verifica que depois do update a mesma quantidade de eventos estavam registrados. Então, no update ele passou pra frente os eventos. E aqui no método if, e até precisa verificar o if. É que o if, ficaria estranho porque é o if with all parâmetros, mas vamos deixar só o if mesmo. O próprio teste já verifica, já diz qual if que a gente tá testando. Então, é isso, os testes do nosso domínio de vídeo é relativamente simples mesmo, não tem muito segredo.

**[06:57]** Ah, uma outra coisa que a gente pode alterar, que a gente até alterou na passada, mas eu acho que vai ficar melhor ainda. É o seguinte, esse cara, vamos tirar isso aqui, e a gente fala que recebe domainEvent direto aqui. O que não vai fazer diferença nenhuma, a gente vai falar que ele passa alguém que implementa o extension do domainEvent. Passar domainEvent direto já é tudo bem também. E aqui a gente só precisa tirar esse cara, e é isso. Ctrl-Alt-O, Ctrl-Alt-L pra formatar. Do you want to remove custom line breaks? Yes. Beleza. Vamos rodar todos os nossos testes da parte de domain de novo, pra garantir que nada quebrou.

**[07:55]** Perfeito, então tudo passando corretamente. Bom, no vídeo de hoje é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes unitários de domain events na classe entity](../m27-video-domain-events/f330-m27-a09-testes-unitarios-de-domain-events-na-classe-entity.md) · [Despachando domain events no videogateway com a facade eventservice](../m27-video-domain-events/f330-m27-a11-despachando-domain-events-no-videogateway-com-a.md) →
