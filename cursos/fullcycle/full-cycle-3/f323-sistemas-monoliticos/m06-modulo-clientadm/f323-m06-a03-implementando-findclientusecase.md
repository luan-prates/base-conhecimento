---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Módulo ClientAdm"
aula: 3
titulo: "Implementando FindClientUseCase"
duracao: "07:01"
status: transcrita
conteudo_id: 8630
video_id: "d23dfda0-bb10-43ac-bfea-3ee2e87a73e3"
temas: []
---

# Implementando FindClientUseCase

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Módulo ClientAdm](f323-m06-modulo-clientadm.md)

← [Implementando caso de uso AddClient](../m06-modulo-clientadm/f323-m06-a02-implementando-caso-de-uso-addclient.md) · [Criando ClientModel](../m06-modulo-clientadm/f323-m06-a04-criando-clientmodel.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente implementou um caso de uso bacana aqui que foi para adicionar um novo cliente. Agora a gente não vai mais buscar adicionar um novo cliente. Nós vamos na realidade buscar um cliente. É esse cara que a gente acaba precisando nesse momento. Então o que eu vou fazer? Eu vou criar aqui no meu use case um find client. Nesse find client o que eu vou precisar? Um find client.usecase.gto.ts E aqui no meu GTO o que eu vou querer? Eu vou passar um export interface find client input GTO. É um ID. Eu vou passar um ID e eu vou ter que retornar aqui no final das contas o meu export interface find client output GTO o ID, o name, o e-mail e o address do cara.

**[01:01]** Ah, tem o created yet, updated yet. Eu vou tirar esse cara aqui. Bom, deixa esse cara aí. Legal? Agora que nós já temos o nosso GTO, o que nós vamos fazer? Nós vamos fazer a criação do nosso caso de uso. Então vamos lá. find client.usecase.spec.ts e o nosso find-client.usecase.ts E aqui o que a gente vai precisar fazer no final das contas? Criar, começar criando os nossos testes. Como eu não quero perder tempo, o que eu vou ter que fazer já de cara aqui? Eu vou copiar esse meu mock porque eu sei que eu vou precisar dele, mas nesse meu caso aqui, nesse meu mock eu vou precisar que o find retorne um cara importante aqui pra mim.

**[01:55]** Então eu vou fazer o seguinte, eu vou criar um const client é igual a new client aqui pra mim. E esse meu novo client, ele vai ter um ID1, um name client, o e-mail xarrobax.com e ele vai ter um address aqui pra mim. Eu tenho que importar esse meu camarada aqui. E agora o meu find aqui, o meu mock vai retornar esse cara. Então mock return value promise.resolve o client que eu vou retornar. Então a gente consegue mockar esse nosso resultado.

**[02:43]** E agora, finalmente, o que eu vou fazer? Eu vou copiar esse describe aqui do outro camarada e nós vamos implementar esse cara. Então vamos lá. find client use case unit test should find a client, o repositório, e aqui é find client use case. O input do nosso use case é o ID. Então aqui eu vou colocar ID 2.1. ID puro, que é onde ele vai buscar no nosso DTO. O resultado, novamente, o que ele vai ter que fazer?

**[03:29]** Ele vai ter que ter chamado o método find, legal? E o nosso ID to be equal to input.id. O que mais que a gente vai precisar? O name vai ter que ser, o name vai ter que ser o client.name. Então vamos mudar aqui client.name, client.email, client.address e eu vou ter que ter aqui também expect created at e o updated at aqui pra gente.

**[04:20]** É isso aí galera? Será que é isso? Implementamos o nosso teste. Agora o que a gente vai fazer? Vamos correr e implementar aqui o nosso caso de uso e ver se esse cara funciona. Então o que acontece? O nosso find, o use case, ele é basicamente a mesma pegada do outro. Os nossos use cases são muito comuns. Então galera, já vamos se acostumando aí, porque daqui pra frente, opa, daqui pra frente a gente vai acelerar bastante pra não gastar tempo com coisa muito repetitiva. Então eu vou copiar esse meu use case antigo do add e vou colar no meu find e vou mudar, obviamente. Eu vou fazer o seguinte, vou apagar tudo que tem aqui em cima e eu vou chamar esse cara aqui de find client use case, vou reimportar a gateway, client repository e aqui é o nosso find client input e aqui é o nosso find client output. Vamos importar.

**[05:29]** Vamos importar. Legal? E agora o nosso input simplesmente é o id, né? Então a gente não precisa nem muito trabalhar aqui nesse aspecto, né? Então eu vou fazer o seguinte, eu vou falar aqui const result é igual a this client repository find e o find que a gente vai colar é input ponto id. É isso que a gente vai fazer a busca no final das contas e obviamente, né, aqui tem que ter um await aqui. E agora a gente vai retornar o resultado, né?

**[06:14]** Eu vou chamar esse cara de client, fica mais fácil, né? E a gente tem esse resultado aqui no nosso use case e em tese o nosso use case ele tá feito. Vamos ver agora npm... Ah não, não vai funcionar, né? Eu tenho que importar esse cara aqui. Vamos nessa, vamos ver se o nosso... Já pensou funcionar de primeira, galera? Difícil, hein? Mas vai que vai. Funcionou de primeira e implementamos o nosso use case. A gente já tem o use case de add, de find. Quais são os próximos passos? Implementar os repositórios, o repositório, depois implementar a façade e depois implementar a factory. Vamos que vamos, galera, porque esse módulo tá atinindo. Vamos nessa.

---

← [Implementando caso de uso AddClient](../m06-modulo-clientadm/f323-m06-a02-implementando-caso-de-uso-addclient.md) · [Criando ClientModel](../m06-modulo-clientadm/f323-m06-a04-criando-clientmodel.md) →
