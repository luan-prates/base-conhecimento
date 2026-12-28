---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Api de cast members"
aula: 3
titulo: "Fazendo-o-bind-da-interface-de-repositorio"
duracao: "01:34"
status: transcrita
conteudo_id: 8152
video_id: "ca0408a9-7a25-4791-9a07-604439d7f470"
temas: []
---

# Fazendo-o-bind-da-interface-de-repositorio

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Api de cast members](f338-m18-api-de-cast-members.md)

← [Criando-o-controller-de-cast-member](../m18-api-de-cast-members/f338-m18-a02-criando-o-controller-de-cast-member.md) · [Criando-a-api-de-cast-members-no-laravel](../m18-api-de-cast-members/f338-m18-a04-criando-a-api-de-cast-members-no-laravel.md) →

## Transcrição

**[00:00]** E o que ainda falta fazer, que é extremamente importante, que é justamente aquele Bind, o Bind do nosso repositor, ou seja, a gente pega o nosso repositor lá e eu troco aquela linguagem de abstração pela implementação, porque lá no nosso user case, a gente injetou a abstração, a interface, assim que tem que ser, e agora, a gente vai através do Largo aqui, onde faz o Bind dele, converter, e fala só, a gente vai injetando essa abstração, coloca essa implementação, que é justamente a implementação real do repositor, justamente nosso eloquente. Então, o link Bind app, nós temos aqui os providers, temos aqui o nosso AppStarsProvider, em registro, a gente vai fazer um novo singleton, vamos ver aqui o nosso novo singleton, a gente diz app, singleton, aqui eu passo a nossa abstração, que é justamente a nossa interface, que é castMember, repositor, interface, então essa é a abstração, e aqui eu falo, vamos colocar essa, injetar essa abstração, não quero utilizar essa abstração, mas sim a implementação, que é justamente a nossa castMember, castMember, eloquente, repositor.

**[01:10]** Apenas isso. Então, com isso agora a gente fez o Bind, e quando a gente fizer o nosso teste em end-to-end, já não vai falhar mais. É isso aí, e bora para as nossas próximas aulas.

---

← [Criando-o-controller-de-cast-member](../m18-api-de-cast-members/f338-m18-a02-criando-o-controller-de-cast-member.md) · [Criando-a-api-de-cast-members-no-laravel](../m18-api-de-cast-members/f338-m18-a04-criando-a-api-de-cast-members-no-laravel.md) →
