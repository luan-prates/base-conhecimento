---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Domain Events"
aula: 6
titulo: "Desregistrando eventos"
duracao: "08:34"
status: transcrita
conteudo_id: 7809
video_id: "5efa0183-1471-4f14-a577-e176e7b18880"
temas: []
---

# Desregistrando eventos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Domain Events](f319-m09-domain-events.md)

← [Registrando nosso primeiro evento](../m09-domain-events/f319-m09-a05-registrando-nosso-primeiro-evento.md) · [Disparando eventos](../m09-domain-events/f319-m09-a07-disparando-eventos.md) →

## Transcrição

**[00:00]** Bom pessoal, o seguinte, agora é hora de a gente começar a desregistrar o nosso evento. Mas eu fiquei pensando em uma coisa aqui nesse meu teste, esse teste nosso aqui pode ter um furo. Qual que é o furo desse teste no final das contas? Eu testei se esse array existe, eu testei se tem um cara dentro dele, mas eu não testei se o cara que está dentro desse array realmente é o nosso handler, ou seja, eu quero ter certeza que o cara que eu registrei é o meu handler, então eu só vou ajustar esse teste aqui para a gente conseguir trabalhar. Então eu vou copiar esse cara, e aqui eu vou pegar o evento na chave 0 do array, porque eu sei que é onde o evento está registrado, e aqui eu vou fazer o seguinte, eu vou colocar toMatch, eu acho que é matchObject, e eu vou colocar o nosso eventHandler, porque esse cara agora aqui tem que ser um eventHandler, então isso aí é um ponto importante, ou ele poderia ser até toBeEqual, mas vamos ver se esse cara já rola aqui para a gente.

**[01:20]** Eu vou rodar somente para garantir que a gente não está vacilando aqui. Aí, passou, então show de bola galera, então estamos nessa. Então agora vamos implementar o unregister, inclusive o meu Autopilot já está me ajudando. Então ele vai colocar aqui, esse meu unregister, o meu Autopilot já está me ajudando, mas eu não quero fazer muita coisa aqui. Esse expect aqui eu não quero, e eu quero fazer o seguinte, eu criei meu evento, criei meu handler, registrei meu evento, eu registrei meu evento e eu tenho que ver se esse meu evento realmente está registrado.

**[02:19]** Então eu verifico que ele está registrado aqui com o expect, agora eu vou desregistrar esse meu evento, e eu vou esperar que esse array exista, porém que o size dele aqui seja zero, basicamente é isso. Então quando eu rodar esse unregister, ele tem que desregistrar esse cara, então esse size aqui tem que ser zero. Vou rodar o nosso teste, não é para passar, vamos seguir um pouquinho de TDD, garantir que isso aqui não é para passar. Vamos lá, não passou mesmo, legal.

**[03:06]** Ele recebeu um, e a gente estava esperando zero, e por que recebeu um? Porque a gente não desregistrou nada, então deixa eu fechar esses arquivos aqui para não nos atrapalhar. Então eu vou aqui no meu event dispatcher, e eu vou no meu unregister agora. Nesse meu unregister, esse cara aqui na realidade é bem simples, porque eu vou pegar no final das contas, eu vou fazer um if esse cara existe, se esse cara existir, eu vou dar um splice nesse cara, então eu vou colocar if dis.eventhandlers eventname, aqui para mim.

**[04:00]** Agora eu vou fazer o seguinte, eu vou criar aqui um const index, é igual a dis.eventhandlers, aqui index off, eu consegui pegar a posição desse cara, e aqui eu vou verificar o seguinte, se esse cara no final das contas existir aqui para mim, eu vou remover ele de acordo da posição. Então eu vou colocar se if index for diferente de menos um, eventhandlers event splice o index um. Então eu vou remover esse cara aqui para mim. Show? Vamos ver se esse nosso teste passa agora aqui galera, vamos lá, eu vou dar um unregister.

**[04:50]** Passou, agora passou, show de bola, e para a gente aproveitar esse vídeo aqui, eu vou registrar, desregistrar todos os nossos eventos, unregister all events aqui para a gente, vamos ver como é que esse nosso autopilot, se ele nos ajuda ou não nos ajuda nesse momento galera. Então, eu criei o evento, registrei o evento, garanti que esse evento existe, registrei, desregistrei todos, e eu espero que não tenha nenhum evento, é isso aí.

**[05:36]** Então agora eu vou dar um run, e tem que falhar, porque a gente não vai conseguir desregistrar todos, tem que falhar, se passar deu ruim, aí falhou, ele esperava um, veio zero, esperava zero veio um, e agora o unregister aqui é o mais fácil né, porque basta a gente zerar esse nosso eventhandlers, esse object né, então eu vou dar um des eventhandlers, abre e fecha a chave, aí ele já desregistra todos esses caras, agora eu vou dar um run aqui para gente, vamos lá, e tem que passar agora, não passou hein, vamos lá, ah eu não espero que ele to be defined, eu registrei, eu não espero que esse cara seja defined, eu espero que esse cara seja um objeto em branco, então esse que é o meu ponto aqui, eu quero que esse cara to be um objeto em branco, tá, vamos ver, ah eu espero que ele seja undefined,

**[07:24]** tá certo, to viajando, to be undefined, tá certo, agora sim, porque eu desregistrei tudo, inclusive as chaves, então realmente ele tem que ser undefined, agora passou, fiou de bola meu povo, então aqui nós fizemos o nosso registro e desregistro dos nossos eventos, nosso event dispatcher, aqui a gente desregistra um, ou seja, eu verifico se esse cara existe, se ele existir eu pego o índice dele, e pegando o índice dele eu simplesmente removo esse cara daqui, legal, e se ele for desregistrado geral, eu simplesmente zero esse cara aqui, agora o por último que falta a gente fazer, a gente vai fazer no próximo vídeo, é o notify, esse notify aqui é o segredo né, porque a gente vai passar o evento e ele vai ter que executar todos os nossos handlers, tá, então vamos fazer isso no nosso próximo vídeo.

---

← [Registrando nosso primeiro evento](../m09-domain-events/f319-m09-a05-registrando-nosso-primeiro-evento.md) · [Disparando eventos](../m09-domain-events/f319-m09-a07-disparando-eventos.md) →
