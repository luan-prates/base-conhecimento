---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Eventos de Domínio"
aula: 6
titulo: "Definir ação do listener do evento de criação de um novo usuário"
duracao: "06:16"
status: transcrita
conteudo_id: 13486
video_id: "ca1b2fe2-f447-4e4b-b2ed-8955126ce419"
temas: []
---

# Definir ação do listener do evento de criação de um novo usuário

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Eventos de Domínio](f340-m13-eventos-de-dominio.md)

← [Disparar evento na camada de infra laravel](../m13-eventos-de-dominio/f340-m13-a05-disparar-evento-na-camada-de-infra-laravel.md) · [Rodar com remote container e atalhos de testes](../m14-final/f340-m14-a01-rodar-com-remote-container-e-atalhos-de-testes.md) →

## Transcrição

**[00:00]** agora a gente vai debugar a nossa integração para verificar se realmente está mandando os eventos ou não. Então para começar aqui vamos por enquanto rodar apenas aquele teste PHP, Artisan, teste, vamos mandar rodar apenas o testes que está dentro de feature, encher o nosso teste do nosso feature core. De core a gente tem o nosso user. De user a gente tem application, use case e temos aqui esse cara. Rodar apenas esse por enquanto. Apenas um que é justamente o disparar o evento. Então a gente já conseguiu debugar. Podia colocar um wallet ali também? Poderia. Podia utilizar e abrir o nosso VSCode em Remote Container? Poderia. Enfim. Agora a gente começa a debugar para entender onde está chegando, para verificar se está disparando logo ou não. Porque se olhar aqui dentro de app logs, não criou o nosso log.

**[00:57]** Então vamos começar a brincadeira. Vou começar aqui a debugar dentro de user, application, use case e estamos nesse carinha aqui. Que é justamente onde dispara o nosso evento. Vou dar um DD aqui. Antes de disparar o evento. Vamos aqui de teste. Roda esse cara. Ele tem que parar o nosso teste. Perfeito, parou. Vou vir aqui depois. Então vem aqui. Roda um teste 2, só para não confundir. Teste 1, tanto faz. Ele tem que chegar. Pegou. Beleza, então disparou o nosso evento.

**[01:45]** Agora eu vou validar se o nosso bind ali funcionou certinho. Então como que eu valido isso? Eu deixo o original. Então quando a gente está disparando esse evento aqui, ou seja, eu estou injetando nessa interface, teoricamente ele está fazendo o bind e mandando este evento que a gente tem aqui. Então logo tem que chegar aqui. Vou dar um DD. Vou colocar um aqui. E vamos ver. Está chegando. Maravilha. Até aqui está ok. E se eu pego o meu evento aqui. Eu tenho todas as informações daquele nosso domínio. Os dados que eu retornei lá.

**[02:31]** Então veja aqui, a gente retornou este evento. E no payload dele, ele me retorna esses dados. Então se eu faço aqui, event.getPayload, eu tenho aqui o array com todas as informações que eu preciso. Então até aqui está perfeito. Está aqui o ID do usuário, o nome. Está melhor do que eu imaginava. Muito bom. Até aqui está ok. Ele está disparando o próprio evento. Beleza. Ah, já sei o que faltou agora. Como está disparando este evento daqui, o evento de domínio, faltou a gente vir lá no nosso, aqui ó, no menu de app, providers, a gente tem o nosso EventSourceProvider.

**[03:16]** É porque no Laravel 11 não tem esse EventSourceProvider. Então a gente tem que pegar esse EventSourceProvider e falar assim, quando tiver este evento, este evento que a gente está disparando aqui, aí eu ligo ele a este listing aqui. Porque ele não tem nenhuma relação até então. Porque até aqui está chegando perfeito. Então tudo o que a gente fez está funcionando perfeitamente. Só faltou este pequeno detalhe que a gente vai trabalhar nele agora. Então para a gente debulgar aqui, como está disparando o evento do nosso vídeo createEvent lá do nosso domínio, o Laravel na versão 11 na realidade ele consegue fazer um listing automático e ele fica verificando, ou seja, vem neste listing aqui e vê qual foi o evento disparado. No caso a gente está tentando entender que foi este evento daqui, userCreateEvent. Não foi este aqui na realidade. O que foi disparado aqui foi aquele evento do domínio lá.

**[04:02]** Então o nosso userCreateEvent, que está lá no nosso domínio. Ist. Vamos remover aqui este nome. Não ctrl-z aqui. Remover este cara. Foi exatamente este que foi disparado, mas é o que está no nosso domínio. A gente deixou o mesmo nome. Ist daqui. Beleza? Então aqui agora eu posso colocar um DD e falar aqui o Listing. Vamos disparar aqui para ver. Veja que agora sim chegou aqui. Então o Laravel consegue de forma mágica ver que este listing está relacionado com aquele evento que foi disparado e aqui eu tenho as informações.

**[04:48]** Então uma vez que eu tenho um evento aqui, eu já tenho todas as informações que eu preciso. Então eu vou dar aqui um event. GetPayload. Perfeito. Aí, eu já tenho todos os dados. Então agora o que é que eu vou fazer? Por enquanto, depois a gente pode pensar na integração, mas aqui já está ótimo. Eu passo aqui o nosso payload, que é a rede de dados. Vai registrar o nosso log. Aqui não vai acontecer nada, obviamente. Não vou ver nada, só passou. Mas, se a gente olhar agora os nossos logs. Logs. Temos aqui o nosso Laravel log com todas as informações do nosso evento. Ou seja, tudo aquilo que eu preciso para fazer a integração. E aqui, a gente criou uma interface do Keycloak, igual a gente fez lá no nosso primeiro microservice.

**[05:37]** Então aqui eu posso definir uma interface do Keycloak. Utilizar um pacote, integrar com essa interface, fazer uma versão de dependência. A gente fez isso com o ReptMQ para fazer com integração com o microservice em Go. Então agora eu posso criar uma interface, injeto essa interface aqui, pego esses dados que eu tenho no meu payload, mando o Keycloak, faço a integração e perfeito. Então, veja que a gente criou toda a nossa dinâmica de eventos do nosso domínio. E a gente intercepta essa dinâmica de eventos do domínio aqui. Justamente aqui, no nosso camada de infra. Então é isso aí e bora continuar. Legendas pela comunidade Amara.org

---

← [Disparar evento na camada de infra laravel](../m13-eventos-de-dominio/f340-m13-a05-disparar-evento-na-camada-de-infra-laravel.md) · [Rodar com remote container e atalhos de testes](../m14-final/f340-m14-a01-rodar-com-remote-container-e-atalhos-de-testes.md) →
