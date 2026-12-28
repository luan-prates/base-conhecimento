---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Domain Events e Interfaces"
aula: 2
titulo: "Evento do domínio de video"
duracao: "04:51"
status: transcrita
conteudo_id: 8379
video_id: "52ed5c34-2406-4deb-9a0d-45b9cb0e497a"
temas: []
---

# Evento do domínio de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Domain Events e Interfaces](f338-m22-domain-events-e-interfaces.md)

← [Eventos de domínio](../m22-domain-events-e-interfaces/f338-m22-a01-eventos-de-dominio.md) · [Repositório de video](../m22-domain-events-e-interfaces/f338-m22-a03-repositorio-de-video.md) →

## Transcrição

**[00:00]** Então agora nós vamos efetivamente implementar o nosso evento do domínio de vídeo. Toda vez que a gente fez o upload de uma mídia para o vídeo, a gente vai disparar justamente este evento. Então tem que criar agora esta implementação. Então como ele está relacionado a nossa parte de domínio, então venho de SourceCore, membro de domínio. Aqui nós já temos o diretório eventos, para concentralizar todos os eventos. Vou criar um novo arquivo aqui e como este evento é exclusivo de vídeo, então vou ser bem nítido, vou falar com o evento de vídeo, o nome do evento, qual que é o nome do evento aqui? VideoCreated, ou seja, acabei de criar um vídeo, aí eu tenho que fazer esse disparamento do evento. Se eu tivesse que disparar um evento, é quando atualiza o vídeo. Aí eu criarei aqui um vídeo, updated, ou seja, vídeo foi atualizado, evento.

**[00:45]** Vou colocar sempre esse sufixo também para saber que é um evento. Embora já está dentro do diretório event, mas acho interessante. Vou definir um namespace para ele aqui. SourceCore, domain, event. E este carinha aqui, ele precisa implementar a interface, a nossa interface event interface. Aqui eu falo que ele precisa implementar a nossa event interface. A ideia agora é porque, como eu implemento essa interface, eu preciso desses dois valores, ou seja, eu preciso retornar aqui o nome do evento, então vamos retornar aqui o nome do evento.

**[01:39]** Eu tenho um string, então eu retorno, o nome do evento vai ser vídeo, created, ou seja, esse aqui é o contexto, e created foi o que aconteceu, a ação, a action. E o payload é os próprios dados do vídeo, então como que eu consigo esse payload aqui, eu arrei com os dados do vídeo que eu preciso aqui, que no caso está do ID do vídeo e do path. Para isso então eu vou precisar criar o nosso construtor. E aqui no construtor eu injeto o nosso vídeo, então vou receber aqui o vídeo, que é a nossa entidade vídeo, e com isso eu consigo ter acesso a todas as propriedades, a todos os atributos do nosso vídeo. Vou criar aqui, então eu já ia criando na forma antiga, eu já posso criar aqui direto, protected, protected, vídeo.

**[02:36]** Beleza, então eu vou receber aqui o vídeo no construtor, e aqui no payload, então eu vou retornar os dados que eu preciso, vou retornar o array, exatamente com os dados que eu preciso, então eu vou precisar do vídeo ID, vou retornar aqui um ID, ou na realidade lá no micro serviço que a gente vai comunicar, de encoder, eu preciso envelhe o ID com o nome de resource, ID, então se eu pego o ID do vídeo, como que eu pego o ID do vídeo? Eu faço dizer, vídeo, ID, pra pegar o ID do vídeo, eu preciso passar também o file path, então aqui pra pegar o file path, eu pego dizer, vídeo, o vídeo a gente tem que abrir aqui pra lembrar o nome, a gente criamos um método que retorna justamente o trailer e o vídeo file, ou precisamente o nosso vídeo file, e aqui eu pego o path, pronto.

**[03:46]** E é isso, nosso evento de domínio pro vídeo está ok, e depois o que a gente vai fazer? Eu não vou fazer agora pra não misturar as coisas, que a gente já está aqui no domínio, vai lá pra infra, pode ficar confuso, mas basicamente a gente vai pegar esse evento aqui, coloca aqui o nosso vídeo, createdEvent, e quando dispara esse evento, aí eu coloco aqui, por exemplo, e pego o nosso, crio um listener, ou seja, uma ação que eu vou tomar aqui, coloco, por exemplo, sendVideoFromWithReptMQ, posso deixar bem claro que é um evento, ou seja, que é um listener, ou seja, uma ação desse evento aqui, que eu estou enviando com o ReptMQ, mas a ideia é essa, então aqui eu tenho o nosso listener que vai fazer exatamente pegar o vídeo, ou seja, o dado desse vídeo que a gente tem aqui, que retorna justamente essas informações, e mandar isso lá pro nosso microserviço de encoder.

**[04:41]** Então é exatamente essa a dinâmica. Deixa eu dar um controle aqui pra evitar falhas, e está pronto. Então, isso aqui vai ser algo bem legal de implementar também.

---

← [Eventos de domínio](../m22-domain-events-e-interfaces/f338-m22-a01-eventos-de-dominio.md) · [Repositório de video](../m22-domain-events-e-interfaces/f338-m22-a03-repositorio-de-video.md) →
