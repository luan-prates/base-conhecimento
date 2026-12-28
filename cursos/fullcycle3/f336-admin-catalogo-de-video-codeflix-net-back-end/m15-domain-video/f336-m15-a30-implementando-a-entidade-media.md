---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain video"
aula: 30
titulo: "Implementando a entidade Media"
duracao: "07:33"
status: parcial
conteudo_id: 9521
video_id: "0be942b5-1362-430e-8add-017ed47585ad"
temas: []
---

# Implementando a entidade Media

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain video](f336-m15-domain-video.md)

← [Teste da entidade Media](../m15-domain-video/f336-m15-a29-teste-da-entidade-media.md) · [Implementando a atualização do status da media](../m15-domain-video/f336-m15-a31-implementando-a-atualizacao-do-status-da-media.md) →

## Transcrição

> A legenda da plataforma termina em 03:21 de 07:33. O restante está pendente.

**[00:00]** Opa! Fala pessoal, tudo bom? Sejam muito bem-vindos, muito bem-vindos a mais uma aula. E bom, vamos aqui, só pra gente ver, aqui na Domain, na mídia. Eu acho que eu não rodei ali na última aula, mas tá quebrando, né? Porque não existe ainda a mídia, se a gente for ver aqui, né? Pô, não existe a mídia, não existe o MidiStatus. Então, bora lá criar. Bora implementar esses carinhas. Primeiro, vamos criar o MidiStatus, que é o que a gente vai precisar. O MidiStatus vai ser o enum, né, das mídias, do status, né, do encoding das mídias. Então, vou add aqui. Criar como class, aí depois a gente muda, beleza? Uma class aqui mesmo. MidiStatus. MidiStatus, beleza. Traz esses carinhas aqui. Esse cara vai ser public, beleza. E aí a gente vai ter alguns tipos, né, de status aí na mídia. O primeiro é o pending.

**[00:46]** Que é quando tá pendente, né, acabei de criar. E, enfim, só criei ali. Ah, é, na verdade, vai ser o enum. Enum, beleza. Aí, bom, acabei de criar, tá pendente, ainda não mandei, né. Bom, uma vez que eu mandei, vai entrar em Processing. Processing, beleza. Que é quando tá processando, né. Bom, uma vez que entrou em Processing, beleza. Fez, e vai me retornar Complete. Vamos determinar, Complete. Ou, eventualmente, né, com algum erro, né. Se retornar algum erro. Beleza, então. Pending, Processing, Complete e Erro. São os carinhas que a gente vai precisar aí. Se surgir mais algum aí, necessidade. Mas, pra frente, a gente vai... Volta aqui, dá uma refatorada, ok. Vamos aqui nas entidades, então. Agora, a gente vai ter também a mídia, né.

**[01:32]** Então, vamos aqui, adicionar, nova class. Mídia, beleza. Vai ser public, né, que a gente vai usar. Fora desse pacote, fora dessa DLL, né. Vai ser ali na nossa use case, vai usar também a mídia. E aí, a mídia, a gente vai ter os carinhas que a gente falou, né. Só pedir aqui, pra ser uma propriedade interna. Bom, a gente vai ter o... Então, vai ser int. Vai ser, na verdade, o string, né, o path. Então, beleza, path. Na verdade, filePath vai ficar melhor, filePath. Na verdade, não precisa nem... É, vou pôr filePath aqui, só pra indicar que é o arquivo inicial, né. Beleza, ok. Também vou ter uma outra propriedade, que vai ser o nosso string.

**[02:17]** IncludedPath. Included. IncludedPath, ok. E também, né, vou ter a última propriedade, que vai ser o nosso status. Que vai ser aqui, então, mídia.status. Que vai ser status. Status, ok. É isso que eu botei aqui. Ah, bom, vou criar aqui o nosso support, né, que é o nosso construtor. Só que aí, a gente, na verdade, né, vai receber um filePath. O IncludedPath ainda vai mandar encodar, e o status a gente não precisa iniciar. Então, o IncludedPath, ele vai ser nulo. Esse cara, ele pode ser nulo. Vamos colocar aqui, marcar que ele pode ser nulo. Ok, falta uma novela boa aqui. E aí, a gente tira ele daqui. E o status, a gente pode colocar aqui, né, mídia.status.

**[03:07]** Opa, mídia.status.pending, né. Na hora que eu criar, eu vou criar um estado pendente. Beleza. Bom, vamos ver, então, se o nosso teste passa. Agora que a gente já tem a mídia aqui. Vamos lá. mídia.instantiate. Rodar.

---

← [Teste da entidade Media](../m15-domain-video/f336-m15-a29-teste-da-entidade-media.md) · [Implementando a atualização do status da media](../m15-domain-video/f336-m15-a31-implementando-a-atualizacao-do-status-da-media.md) →
