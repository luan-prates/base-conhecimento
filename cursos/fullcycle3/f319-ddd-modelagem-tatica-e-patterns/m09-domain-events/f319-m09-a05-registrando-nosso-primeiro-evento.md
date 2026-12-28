---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Domain Events"
aula: 5
titulo: "Registrando nosso primeiro evento"
duracao: "05:12"
status: transcrita
conteudo_id: 7808
video_id: "9294737f-cb34-4d76-9efe-c479286375e8"
temas: []
---

# Registrando nosso primeiro evento

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Domain Events](f319-m09-domain-events.md)

← [Criando evento e event handler](../m09-domain-events/f319-m09-a04-criando-evento-e-event-handler.md) · [Desregistrando eventos](../m09-domain-events/f319-m09-a06-desregistrando-eventos.md) →

## Transcrição

**[00:00]** Bom, pessoal, no nosso vídeo anterior, a gente criou tudo o que a gente precisava para conseguir agora, conseguir realizar esse teste, né? Então, é o seguinte, a gente tem que começar a fazer essa implementação do nosso Event Dispatcher agora aqui, legal? Uma das coisas que a gente percebeu e que está muito claro é que a gente precisa desse Guest Event Handler aqui para a gente. Então, o que eu vou fazer aqui para a gente? Vamos lá. Vamos lá nesse nosso Event Dispatcher e eu sei que eu vou precisar desse nosso método chamado Guest Event Handler, né? Mas para isso, o que eu vou precisar internamente aqui? Eu vou precisar ter alguma variável onde eu tenha o registro de todos esses eventos.

**[00:49]** Então, eu vou fazer o seguinte, tá? Deixa eu arrumar meu microfone aqui, só para eu conseguir digitar melhor. Eu vou criar aqui uma variável chamada Private Event Handlers. Olha o meu Copilot me ajudando aqui, galera. Parece mentira, mas ele fez exatamente o que eu queria. Então, é o seguinte, eu vou passar o nome do evento como uma string, legal? E o tipo desse cara aqui pode ser uma lista de Event Handler interface, ou seja, eu posso passar diversos Event Handlers aqui para mim, legal? Basicamente é isso, ou seja, eu vou ter uma lista de Event Handlers aqui para mim. Agora, o que eu vou fazer? Eu vou dar um Get, Get Event Handlers aqui para mim, Event Handlers, dessa forma aqui onde eu vou retornar todos os meus Event Handlers, é isso?

**[01:50]** Deixa eu ver se o meu Copilot não fez sacanagem, não, eu não preciso disso. Basicamente aqui, eu quero retornar o seguinte. Galera, eu vou escrever de novo porque o Copilot me atrapalhou, tem hora que ele ajuda, tem hora que ele atrapalha. Vou dar um Get Event Handlers, onde o tipo disso vai ser um Event Name, que vai ser uma string, sendo que o resultado vai ser um Event Handler interface com uma lista, que agora sim, onde eu vou retornar o Event Handler aqui. Show galera, então agora ficou claro aqui para mim, ou seja, eu tenho o meu Event Handler e eu vou recuperar esse Event Handler.

**[02:43]** Então, se eu chegar aqui no meu teste, cadê o meu teste aqui? Ele já não está mais dando check para mim, tá vendo? Então beleza, eu tenho o meu Event Dispatcher aqui. E agora, o método principal que a gente tem nesse momento é registrar o nosso evento. E é esse que é o nosso ponto importante aqui. Como que eu vou registrar o meu evento, galera? Primeira coisa, eu preciso ver se esse evento já existe, tá? Ou seja, se eu já tenho esse evento ali na minha chave. Então eu vou fazer o seguinte, se esse evento .EventHandlers .EventName não existir, legal?

**[03:29]** Eu vou criar esse array com ele vazio. Olha só que maravilha galera, esse Copilot, tem hora que ajuda, tem hora que atrapalha. Então se esse cara com esse nome não existir, eu vou criar ele como uma lista vazia. E agora eu só vou dar um push, eu só vou adicionar esse Handler nele aqui para mim. Então eu vou dar um Disp.EventHandlers .EventName.Push aqui para mim, tá? Então o que que acontece? É assim que eu estou registrando. Toda vez que eu passar o nome do evento, ele vai criar a chave. E eu vou estar dando o push no meu objeto, que é o meu Handler, tá? Então basicamente aqui. Então eu posso ir adicionando quantos eventos aqui eu vou querendo. Se esse evento tiver o mesmo nome, ele coloca no array.

**[04:15]** Se não, ele cria um array em branco e depois coloca no array. É basicamente isso que acontece. Agora vamos ver aqui se no nosso teste ele acaba funcionando isso aqui, galera. No final das contas, é isso que a gente está testando. Então a gente coloca, registra o nome, bota o Handler. Verifica se esse array existe e se ele existisse ele tem um cara aqui pra gente, legal? Então vamos dar um run aqui. E vamos ver se esse cara vai funcionar, se esse nosso register vai funcionar. Passou! Quer dizer que funcionou o registro desse nosso primeiro evento, legal? Agora, no nosso próximo vídeo, a gente vai fazer um pouquinho diferente, né?

**[05:01]** Nós vamos desregistrar esse evento e nós vamos desregistrar tudo também. Então vamos lá pro nosso próximo vídeo.

---

← [Criando evento e event handler](../m09-domain-events/f319-m09-a04-criando-evento-e-event-handler.md) · [Desregistrando eventos](../m09-domain-events/f319-m09-a06-desregistrando-eventos.md) →
