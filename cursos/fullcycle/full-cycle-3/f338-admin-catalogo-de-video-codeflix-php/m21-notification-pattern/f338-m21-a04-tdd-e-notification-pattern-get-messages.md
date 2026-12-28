---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Notification Pattern"
aula: 4
titulo: "TDD e notification pattern get messages"
duracao: "05:54"
status: transcrita
conteudo_id: 8359
video_id: "20b590f8-f26e-4773-908d-596e2bfec466"
temas: []
---

# TDD e notification pattern get messages

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Notification Pattern](f338-m21-notification-pattern.md)

← [TDD e notification pattern haserrors](../m21-notification-pattern/f338-m21-a03-tdd-e-notification-pattern-haserrors.md) · [TDD e notification pattern recuperar erros por contexto](../m21-notification-pattern/f338-m21-a05-tdd-e-notification-pattern-recuperar-erros-por.md) →

## Transcrição

**[00:00]** E agora, para finalizar a nossa Notification Pattern, o que eu vou fazer, ou seja, finalizar a classe que vai armazenar os nossos erros, que a gente já apresentou eles tudo de uma vez. Eu vou criar um outro método aqui, que vai retornar para mim um string com todos os erros que estão armazenados. Então, eu vou fazer o nosso novo teste, com o teste message, mais um message no singular. Então, basicamente, eu quero que ele me retorne um string com todos os erros, falando qual for o contexto, uma opção de filtrar o contexto e a mensagem de erro. Beleza? Então, eu criei aqui o nosso Notification, vou adicionar um novo erro, lembrando que você pode fazer um teste para adicionar vários erros também, para verificar se está certinho.

**[00:50]** Beleza? Então, eu adicionei um novo erro aqui e eu vou definir aqui lá dentro do nosso Notification Preciso de um método chamado message, e esse é o cara que vai retornar um string. Uma de message, um singular, já que retorna um string, e como eu quero que ele defina o tipo de retorno a string, eu faço um disso, assertIsString, então eu estou garantindo que esse método vai retornar um string, se ele retornar um string, vai dar erro. Falta aqui, falhou, tem que falhar o mesmo, e agora vem aqui e implementa o nosso CliqueFunction message, que vai retornar uma string, e como eu faço para retornar a string, vamos armazenar aqui uma variável chamada message, que vai ser do tipo string, inicia ela com um vazio, agora eu faço um forEach nas nossas mensagens de erro que estão acumuladas nessa tributa aqui, nos nossos erros, e erro é o que a gente tem, a gente tem o contexto e a mensagem, então logo, eu vou empilhar aqui nessa mensagem, então pego o message, vou empilhar nele, um ponto igual, para concatenar, entre essas duplas, eu vou passar o erro, então vou passar o contexto, dois pontos, a mensagem, é assim que esse notificador padrão trabalha, que

**[02:36]** esse pattern notification trabalha, message, no final coloca uma virgulhosinha, tipo como se fosse um implode mesmo, podia fazer um implode também, beleza, e no final, simplesmente retorna a message, maravilha, aqui eu vou dar um dump, só para a gente ver o que nós temos de retorno, um dump, rola aqui, arranque message not found, por que? aqui eu passei mensagem, aí me quebra, se não encontrar H aqui, manda onde tiver mensagem para message, vou guardar todos os testes do arquivo, ctrl alt F, só o ultimo que falhou, beleza, o que ele está falando aqui, retorno string, só que não retorna nada, retorno pp, botão return, beleza, volta aqui de novo, faz o teste agora, beleza, vai retornar aqui o vídeo e a mensagem, vídeo com texto, dois pontos e a mensagem de erro, no final uma virgulhosinha por que a gente fez um implode, beleza, está mais ou menos como eu quero, vou tornar uma nova mensagem só para a gente testar, aqui só de title is required, e aqui eu vou falar por exemplo description is required, modo, e veja que concatando certinho, retorna o seu contexto, vídeo, title is required, e no outro contexto de vídeo também, description

**[04:20]** is required, beleza, então aqui já está ok, e já está retornando a mensagem exatamente como eu preciso, agora eu posso verificar também se realmente a mensagem está do jeito que eu preciso, ou seja, aqui eu já vi que está do jeito que eu preciso, então eu vou copiar aqui o texto dessa mensagem, e eu quero retornar exatamente isso, você aqui me diz, acerte equals, e o que eu esperava, expected, isso, e o que tem atualmente, é isso, então veja que está exatamente como eu quero, dois contextos, e perfeito, no final está uma virgulhosinha, acho que eu não copiei, vou copiar e abrir a virgulhosinha, beleza, bota de novo, e está passando, então é exatamente o que a gente precisa, então eu tenho um message que retorna para mim todas as mensagens, eu tenho aqui o que retorna os erros em si, que aí eu posso formatar do jeito que eu quero, que é esse daqui, é o nosso getErrors, que retorna o array com todos os erros, aí você formata como precisar, temos o question, temos o que verifica se tem erros, e por último o que faz um toString, simplesmente retorna praticamente as mensagens no formato string, então basicamente a nossa class modification pattern está ok, e agora o que a gente vai fazer é utilizar ela, então é isso aí, e bora para a prática.

---

← [TDD e notification pattern haserrors](../m21-notification-pattern/f338-m21-a03-tdd-e-notification-pattern-haserrors.md) · [TDD e notification pattern recuperar erros por contexto](../m21-notification-pattern/f338-m21-a05-tdd-e-notification-pattern-recuperar-erros-por.md) →
