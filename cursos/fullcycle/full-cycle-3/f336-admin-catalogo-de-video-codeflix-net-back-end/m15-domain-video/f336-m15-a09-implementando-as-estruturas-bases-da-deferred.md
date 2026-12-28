---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain video"
aula: 9
titulo: "Implementando as estruturas bases da Deferred Validation"
duracao: "08:06"
status: transcrita
conteudo_id: 9500
video_id: "6dd5ae21-e91f-4eaf-9af9-c58d65fe9863"
temas: []
---

# Implementando as estruturas bases da Deferred Validation

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain video](f336-m15-domain-video.md)

← [Primeiro teste do Video Validator](../m15-domain-video/f336-m15-a08-primeiro-teste-do-video-validator.md) · [Implementando o NotificationValidationHandler](../m15-domain-video/f336-m15-a10-implementando-o-notificationvalidationhandler.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, beleza? Sejam muito bem-vindos, muito bem-vindos a mais uma aula. E bom, vamos dar continuidade aqui, né? A gente tem aqui o nosso Notification Validation Handler, o nosso Video Validator, porém, a gente vai precisar construir algumas estruturas antes aí, né? Estruturas bases para esses caras aqui. Então vamos lá, o que a gente vai ter? Esse Notification Validation Handler é o cara que vai lidar com os erros de validação. A gente vai ter a estrutura base, Validation Handler, ok? E o Validator, a gente vai ter uma estrutura base, que é o Validator realmente, que é o cara que vai lidar ali com a validação de fato, né? Ele vai receber o vídeo, vai receber o handle, e vai executar a validação chamando aquele handle, ok? Então bora lá, vamos primeiro criar aqui as nossas estruturas bases.

**[00:45]** Então essa aula vai ser criando as estruturas bases ali para a nossa validação. Na próxima aula a gente de fato implementa a validação, beleza? Bom, primeiramente eu vou vir aqui no nosso domênio, porque é parte do domínio, né? Aqui a gente tem uma paixão Validation, então nesse cara aqui eu vou criar alguns carinhas novos, né? A gente está tendo o Domain Validation, que é uma classe que tem alguns métodos estáticos ali, né? Para a validação, e agora nesse novo modelo a gente vai ter alguns carinhas, né? O primeiro deles que eu vou trazer aqui vai ser o ValidationError, na verdade. Vou colocar aqui, ValidationError, ok? Esse ValidationError, ele vai ser público, porque a gente vai jogar ele para as somadas de cima. Ele vai ser um record, na verdade, né? Porque vai ser uma classe, record.

**[01:33]** E aqui eu vou tirar esses caras, e ele vai ter somente uma mensagem, String Message, ok? Que vai ser o erro em questão, né? Ele vai ter uma mensagem que é a mensagem do erro em questão. Beleza, o ValidationError vai ser o cara que vai carregar as mensagens de erro, as validações, né? A gente vai ter o nosso ValidationHandler, que é o cara que vai lidar com os erros. Vai ser uma classe abstrata, então eu vou vir aqui, Validation, Add, Class, ValidationError, perdão, ValidationHandler, né? ValidationHandler é o cara que lida com os erros. Ele vai ser um cara. Esse cara, ele vai acabar... ele não precisa subir.

**[02:18]** Na verdade, ele vai precisar subir sim, né? As outras somadas vão precisar subir. Ele vai ser um public, class, abstrato, né? Abstract, ok? Vamos ver esses carinhas aqui. Belezinha. Então, public, abstract, class, ValidationHandler, ok? Então, vamos lá. E bom, o que esse cara vai ter aqui, né? De abstrato, né? Ele vai ter apenas o handle do evento, né? Vai ser um public, abstract, handleError. Esse handleError aqui, ele vai receber o erro, né? Que vai receber um ValidationError, ok?

**[03:07]** Que vai ser o erro. Na verdade, é, isso, o erro. O erro, ok? Public aqui ele está reclamando... Ah, é do retorno, né? Não precisa de retorno, vai ser void mesmo. Beleza. E aí, eu também já vou colocar aqui um carinha. Public, não vai ser abstrato, né? Void handle, porque às vezes eu mando só o string também. Eu não preciso mandar o error e tal, né? Então, eu vou pôr aqui handleError. Opa! SemanaString, né? String message. Ele vai apenas, né, chamar o nosso handleError. New.

**[03:53]** ValidationError. Recebendo a message. Ok? Só pra ficar mais fácil esse carinha de cima, né? Pra nem sempre eu precisar colocar o ValidationError aqui. Mas é bom a gente usar ele. Então, esse cara vai ser só pra facilitar. Eu mando a string direto e ele acaba chamando esse cara aqui de cima. Beleza. Então, ok. A minha classe base, a minha classe abstrata pro ValidationHandler vai ser esse cara. Beleza. E agora, a gente vai criar o nosso validator, né? Que também vai ser uma classe base aí pra gente trabalhar. Então, eu vou vir aqui, criar a nossa classe base do validator. Add new class. Validator.

**[04:40]** Esse cara também vai ser uma classe abstrata. Bom, ele vai ser público. Public. Abstract. Ok. Posso remover esses carinhas aqui. Belezinha. O que ele vai fazer? Ele vai ter o validate, né? Que vai ser public. Abstract. Void. Validate. Ok. E ele vai receber no construtor dele. Ele vai ter aqui um handle, né? Private. Na verdade, não vai ser private. Vai ser protected, né? Porque as classes que implementarem, né? Que herdarem aqui do nosso validator, elas vão poder usar esse cara. Vai ser protected. ValidationHandler.

**[05:27]** Let's go. Handler. Ok. E aí, a gente vai ter aqui o nosso... Se... Vamos ver se ele vai preencher. Se torna. Na verdade, não é se torna. Ele acabou aqui. Setorf. Ele está dando um... Vamos ver se ele está falando aqui. Setorf. É o setorf que eu queria implementar. Isso. Beleza. Então, o que eu vou fazer aqui, né? Essa minha classe do validator, ela vai receber o handle. E vai colocar ele aqui. Aqui ele está reclamando. Field not private. Ah, tá. Ele está reclamando do nome, né? Mas os itens privados a gente deixa com underline handle assim mesmo.

**[06:13]** Só para a gente deixar que ele é privado, né? Esse aqui, na verdade, é o re-sharper reclamando. Ele está falando que eu podia colocar handle mesmo. Mas vamos deixar assim por enquanto. Ok? Aqui eu posso usar o read-only. Somente ali no começo, né? Que eu vou setar o handle. E ele vai vir no construtor. Ok? Então, não preciso me preocupar aqui em mudar ele depois, né? Até melhor. Ok? Belezinha. Então, e eu vou ter o validator. O validator é o cara que vai de fato validar, né? Eu vou receber um handle ali e executar o validator. Ok? Então, bom. Olhando aqui, a gente já tem, então, o nosso validator. Validation handle. Que ele vai lidar com os erros. Eu tenho o meu validator. Que recebe o validation handle. E a gente tem o nosso validation error, né? Que é o carinha que vai carregar a mensagem de erro.

**[06:58]** Então, bom. De estrutura base, são essas três. A estrutura básica que a gente precisa. A base ali, né? Pra gente partir, então, pra criar os próximos itens. É criar o nosso validation handle, que é o de notificação. E também criar o nosso validator do vídeo, né? Ok? Mas isso a gente faz na próxima aula, então. Pra gente quebrar certinho, né? Nessa parte, a gente fez a estrutura básica. Que ela serviria pra qualquer outro tipo de validator ali. O cache member validator. Category validator. E assim por diante. E a gente tem também o vídeo, né? Que é o que a gente vai apresentar na próxima. Então, a gente podia usar essa base aqui pros outros também, né? Então, fica à vontade. Se você quiser fazer algum refactoring depois. Trocando em algum outro também. É apenas pra mostrar um outro tipo de validação, né? Um exemplo super legal ali. Que o Valgar não traz pra gente.

**[07:44]** E é super útil. Porque, às vezes, sua validação é tão complexa, né? Que é melhor você esplitar em dois objetos. Um objeto com a lógica da validação. Outro objeto com a lógica de comportamentos. Às vezes, realmente faz muito sentido isso. Ok? Bom, muito obrigado por estar comigo até aqui. E na próxima aula, a gente parte pra implementar, então, o vídeo validator, beleza? Muito obrigado. Abração. Até lá.

---

← [Primeiro teste do Video Validator](../m15-domain-video/f336-m15-a08-primeiro-teste-do-video-validator.md) · [Implementando o NotificationValidationHandler](../m15-domain-video/f336-m15-a10-implementando-o-notificationvalidationhandler.md) →
