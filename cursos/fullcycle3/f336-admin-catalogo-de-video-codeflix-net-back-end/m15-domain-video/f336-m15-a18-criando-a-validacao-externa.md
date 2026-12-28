---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain video"
aula: 18
titulo: "Criando a validação externa"
duracao: "06:45"
status: transcrita
conteudo_id: 9509
video_id: "b2ab4960-bc3c-4e8b-9b43-a285d115e835"
temas: []
---

# Criando a validação externa

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain video](f336-m15-domain-video.md)

← [Exemplo de como pegar os erros de validações com validação interna](../m15-domain-video/f336-m15-a17-exemplo-de-como-pegar-os-erros-de-validacoes-com.md) · [Caso de teste do Validate em caso de estado inválido](../m15-domain-video/f336-m15-a19-caso-de-teste-do-validate-em-caso-de-estado.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal! Seja muito bem-vindo, muito bem-vinda a mais uma aula. E bom, na última aula a gente desfez ali a nossa validação, que a gente havia colocado a validação dentro da nossa própria entidade de raiz de agregação ali, e agora a gente vai fazer uma validação que ela é externa, na verdade. A gente vai deixar por conta do cliente, do componente que estiver manipulando a nossa entidade para verificar a validação ou não através de um método exposto pela entidade. A gente não está vazando responsabilidade de validação para, enfim, para um componente externo. A responsabilidade está dividida ali em uma classe de validação, mas ainda assim dentro da nossa entidade de raiz de agregação vídeo. Então vamos lá, vamos pegar ela aqui. Bom, os nossos testes aqui estão passando, continuam tudo passando, vamos rodar, só para garantir.

**[01:00]** Vídeo e a validação, tudo passando, belezinha? Então agora o que a gente precisa? Esse teste vai ser do vídeo, na verdade, eu quero confirmar que o vídeo está conseguindo se testar, ele acaba que eu consigo testar ali por ele, que vai ser o validate. Então, com a pescada, vou criar um novo teste aqui, novo teste criado, vou vir aqui então, displayName vai ser validateWhenValidState, então vai validar quando estiver no estado válido, ok? É o que eu preciso, que ele valida ok quando estiver no estado válido.

**[01:52]** Então vamos lá, aqui, tudo aqui eu posso, na verdade aqui, eu posso até fazer, já pegar o, eu nem preciso instanciar ele de novo, né? Eu posso trancar essa galera toda daqui, vir aqui, trancar essa galerinha daqui, e o meu vídeo, né? Vou colocar aqui, né? ValidVideo, né? Se eu colocar ValidVideo, vai ser igual a nossa fixture, fixture.getValidVideo Vai pegar um vídeo válido, beleza. Então, bom, já sei que o vídeo é válido, né? Minha fixture já trouxe um vídeo válido, vou vir aqui, né? ValidVideo, né? ValidVideo, ValidVideo.validate, ok?

**[02:42]** E esse validate, né? Ele vai receber o nosso handler, o handler de validação. Então eu vou vir aqui, var, né? NotificationHandler, igual a new, notification, na verdade é NotificationValidationHandler, ok? Ok, então eu pego aqui o meu NotificationHandler, NotificationHandler, ok? E aí eu vou passar pra dentro desse cara aqui, e ao final eu preciso só dar um double check, se não deu nenhum erro, né? Então eu venho aqui, NotificationHandler, ponto, hasErrors, opa, hasErrors, shouldBeFalse, shouldBe, eu posso pôr shouldBeFalse aqui, né? Tem que ser falso, ok?

**[03:39]** E, bom, o hasErrors já vai contar a quantidade de erros. Então, bom, quando tiver tudo ok, eu preciso que o validate me retorne que está tudo ok. É isso que eu preciso aqui nesse método, ok? Então, beleza. Bom, já vamos lá, então, implementar esse cara, né? Aqui a gente não precisa nem falar, é que não está passando, na verdade não vai nem buildar, porque a gente não tem o validate ali na classe, ok? Então, realmente, não está passando. Vamos lá, então, criar esse cara. Eu vou dar aqui, né? CreateMethod, vamos lá pra ele. Validate aqui. Vai ser void mesmo, porque os erros eu vou retornar no meu NotificationHandler, ok? E aqui, o que eu vou fazer? Eu vou criar, né, um novo NewVideoValidator. Opa. NewVideoValidator.

**[04:28]** Validator, ok. Vamos lá. Bom, para as próximas aulas eu vou desativar o Copilot, porque ele já não está entendendo bem. E aqui, né, eu recebo o vídeo, né? Quando eu crio um NewVideoValidator, eu recebo o vídeo que eu quero validar. Eu vou passar esse cara mesmo, né? E aí eu recebo, né, o handle de validação, que é o que eu recebi aqui também. Então, Notification. Na verdade, eu não vou receber um NotificationHandler, né? Porque senão fica muito... eu posso querer usar outro tipo de ValidationHandler. Então, eu vou receber só um ValidationHandler aqui. E aqui também eu não vou dizer que ele é um... vou chamar ele só de Handler. Ok. Então aqui eu recebo um Handler. Vou até aqui. E aí eu chamo o Validate desse cara. Ele vai preencher o meu Handler com eventuais problemas, né?

**[05:16]** E aqui eu nem posso tirar esse cara e fazer assim. Beleza. Então agora, eu não vou chamar ele aqui. Esse cara, ele vai ficar com a responsabilidade do objeto, componente, cliente da nossa entidade. O componente ali que ele vai estar orquestrando nossa entidade. Então fica por conta dele fazer essa validação e tomar as devidas providências. É só para mostrar uma maneira diferente. A gente poderia fazer aqui dentro ou fazer como a gente vinha fazendo até aqui. Mas é só para mostrar uma maneira diferente de dividir a validação para um outro componente, para outra classe. Também de jogar essa responsabilidade para o cara que vai... No Use Case ele também pode, né? Ele tem regras de aplicação ali nele, né? E regras de negócios, regras de negócios e aplicação nele. Então ele pode fazer isso, né? Agora, poxa, o que é um vídeo válido aí é o domínio que vai saber.

**[06:03]** Mas o Use Case pode eventualmente chamar o Validate ali e tomar as providências necessárias para isso. Beleza? Então ok. A gente tem o Validate aqui já. E em tese, né? Nosso teste aqui está completinho. Vamos ver então se quando está tudo certo ele realmente vai passar bonitinho. E aí na próxima aula a gente faz um teste de um caso, erro, né? De um caso de erro aí para ver se ele... Beleza. Validate. When? Validate. Passou? Validou? Não trouxe nenhum erro? Tudo certo. Na próxima aula a gente parte para criar aqui então um caso, né? Um teste do cenário que vai dar logo um erro. Só para a gente ter certeza aí. Beleza? Bom, muito obrigado por estar comigo mais uma aula e até a próxima aula. Abração. Valeu!

---

← [Exemplo de como pegar os erros de validações com validação interna](../m15-domain-video/f336-m15-a17-exemplo-de-como-pegar-os-erros-de-validacoes-com.md) · [Caso de teste do Validate em caso de estado inválido](../m15-domain-video/f336-m15-a19-caso-de-teste-do-validate-em-caso-de-estado.md) →
