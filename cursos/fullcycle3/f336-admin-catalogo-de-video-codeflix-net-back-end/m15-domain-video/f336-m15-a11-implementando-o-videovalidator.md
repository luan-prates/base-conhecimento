---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain video"
aula: 11
titulo: "Implementando o VideoValidator"
duracao: "05:44"
status: transcrita
conteudo_id: 9502
video_id: "e2198cb3-f7d3-4180-b22b-dda52809e3b0"
temas: []
---

# Implementando o VideoValidator

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain video](f336-m15-domain-video.md)

← [Implementando o NotificationValidationHandler](../m15-domain-video/f336-m15-a10-implementando-o-notificationvalidationhandler.md) · [Testando o validator para títulos muito longos](../m15-domain-video/f336-m15-a12-testando-o-validator-para-titulos-muito-longos.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E, bom, nessa aula aqui a gente vai partir, então, para a implementação, de fato, do nosso vídeo Validator, beleza? Bom, vamos lá, então. Eu vou puxar aqui, né? Vamos lá no nosso... Aqui a gente tem o Validator, porém, a gente vai criar... tem o Validation, na verdade, né? Que é a estrutura base ali, o Validation que a gente já tinha antes. Mas agora a gente vai criar uma nova caixinha, que vai ser Validator. Que vai ser onde a gente vai colocar os nossos Validators. Validator. Ok? Seguindo aqui o singular, né? Apesar de que o exception aqui ficou no plural, né? Mas, ok. Como está os outros no singular, vamos seguir no singular, né? Colocar no plural também está tranquilo, só colocar tudo no plural, né? Seguir aí o padrão. Beleza, então, vou pegar aqui uma classe, né?

**[00:46]** Criar uma classe, na verdade, que vai ser o nosso vídeo Validator. Aqui a gente vai colocar os Validators, né? No caso, aqui a gente vai ter do vídeo, provavelmente, de alguma outra entidade, ou velho-lobo desse, dessa agregação também. Mas vamos lá. Vídeo. Validator. Ok? Beleza, esse cara vai ser public. Porque, bom, a gente tem algumas opções ali na frente, né? Que vai ser chamar esse cara dentro do próprio domínio, dentro da própria agregação, ou deixar esse cara para ser chamado pelo nosso use case. Public class, vídeo Validator. Ok? E esse cara vai implementar o nosso Validator. Validator. Nossa classe abstrata Validator. A gente está reclamando aqui, né? Porque a gente precisa, então, implementar alguns carinhas.

**[01:34]** É, na verdade, né? Também aqui, porque seria Validation, Validator. Aí agora, porque a gente precisa implementar os nossos carinhas. Talvez aí para você não apareça assim, é porque eu estou usando o ReSharper, né? Então ele aparece um pouquinho diferente aqui, a maneira como ele pede para eu implementar. Então aqui, a gente vai receber o Validation Handler. E eu também vou ter o vídeo aqui, Private, Read Only, Underline Vídeo. Ok? É, na verdade, vai ser do tipo Vídeo. Opa, se é tipo Vídeo, não. Vídeo Validator, né? Deixa eu trazer ele para cá. Belezinha, Vídeo Validator, né? Eu vou receber um vídeo. Esse vídeo aqui vai ser o cara que eu vou receber primeiro. Vídeo, Vídeo.

**[02:20]** E aí eu chamo o nosso Base. E além de chamar o Base, eu vou apagar aqui que eu posso fazer um Expression Body aqui. Eu coloco o Vídeo também. Beleza. Então aqui eu já vou ter preenchido esse cara, né? Logo no construtor. E na hora que eu chamo o Validate aqui, o que eu farei? Bom, aqui é onde vai acontecer a validação de fato. E aí eu vou chamando, eu tenho aqui dois caras, né? O nosso Vídeo e o nosso Handler. E aí eu vou chamando ele. Porém, por enquanto, a gente não precisa de nada aqui. A gente não vai fazer nada, né? Porque aqui já é o suficiente para o nosso teste passar. Então depois a gente vai pensando em cada caso de teste, né? Ali o título, ele vai ter um limite, a descrição vai ter um limite também. A gente vai pensando em cada caso de teste e vai implementando esses casos aqui. Mas por enquanto, então, esse carinha aqui vai ser o suficiente.

**[03:07]** Vamos lá no nosso teste que a gente já havia feito, que ele está quebrando. Você vê aqui no VideoValidatorTest. Ele está quebrando, né? Deixa eu só ver se eu chamei corretamente. VideoValidatorTest, ok. VideoValidatorTest, é esse mesmo? Aqui o nosso VideoValidator, a gente tem que trazer, né? Import, beleza. Agora ele vai achar o VideoValidator. Aqui ele está reclamando. Valid video is not new here. Argument you cannot convert from object to. Ah, ele ficou como object lá? Deixa eu só ver. Não, ele realmente está como vídeo aqui. Talvez eu retornei como object aqui no meu get. Ah, é verdade, ele acabou retornando como object, mas na verdade é um vídeo, né?

**[03:55]** Na verdade é o DomainEntityVideo. Boa. Belezinha. E aqui ao invés de getEvers, a gente acabou mudando esse cara para Evers. Evers. Ok. Esse cara vai ser um... RegionOfCollection. Então eu não tenho Resilience nesse cara. HaveCount, né? Beleza. Então agora, ok, eu já tenho aqui o meu NotificationValidationRender. Aí eu criei um vídeo validator, né? Passei aqui o meu NotificationRender para ele. Mas como eu estou com um vídeo válido, é para ele não ter colocado nada, né?

**[04:40]** Aqui nas minhas notificações de erro. Então vamos ver se esse carinha realmente está rolando certinho. Vamos ver aqui. Está aqui no nosso validators. Vamos rodar esses dois caras. Esse e esse. Vamos dar run. E beleza, passou. Passou realmente porque a gente não tem nenhuma validação aqui ainda. Mas bom, aqui a gente já deu para ver, né? Poxa, agora quem vai validar vai ser o vídeo validator para validar o meu vídeo, né? Então a gente fez ali o DeferredValidation, né? Que o Valgar não traz, né? E colocou a responsabilidade de validar no vídeo validator. E daqui a pouco a gente vai levar esse cara para dentro do vídeo também.

**[05:25]** Aí a gente vai falar um pouco mais. Mas por enquanto vamos focar em fazer a validação do nosso vídeo. E criando aqui as validações que a gente tem aí. Beleza? Bom, muito obrigado por estar comigo mais uma aula. Até a próxima. Abração. Valeu.

---

← [Implementando o NotificationValidationHandler](../m15-domain-video/f336-m15-a10-implementando-o-notificationvalidationhandler.md) · [Testando o validator para títulos muito longos](../m15-domain-video/f336-m15-a12-testando-o-validator-para-titulos-muito-longos.md) →
