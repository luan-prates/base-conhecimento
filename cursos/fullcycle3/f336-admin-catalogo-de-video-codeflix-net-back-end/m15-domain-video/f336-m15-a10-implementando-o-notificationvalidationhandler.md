---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain video"
aula: 10
titulo: "Implementando o NotificationValidationHandler"
duracao: "07:39"
status: transcrita
conteudo_id: 9501
video_id: "3835584a-7c95-4dae-8081-255dfcd99c4e"
temas: []
---

# Implementando o NotificationValidationHandler

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain video](f336-m15-domain-video.md)

← [Implementando as estruturas bases da Deferred Validation](../m15-domain-video/f336-m15-a09-implementando-as-estruturas-bases-da-deferred.md) · [Implementando o VideoValidator](../m15-domain-video/f336-m15-a11-implementando-o-videovalidator.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E bom, nessa aula aqui eu vou dar para o segmento, a nossa parte de validação. Na verdade, eu havia falado que a gente ia implementar aqui o validator do vídeo, mas vamos focar primeiro em implementar o NotificationHandleValidator, porque eu vou precisar explicar um pouquinho dele. A gente já sabe aí que o Notification é uma técnica usada para acumular ali, empilhar as mensagens de erro, para depois saltar tudo de uma vez, para não ficar dando exception a cada mensagem de erro, isso é bem legal. Mas bom, eu vou focar nessa aula somente no NotificationError, na verdade, no NotificationValidationHandle, para a gente focar bem nele ali e o contexto ficar bem focado nele, para caso você queira voltar para revisar e algo assim, ok? Então vamos lá.

**[00:45]** A gente tem aqui a nossa classe base, que é o nosso ValidationHandler, né? ValidationHandler aqui. Então, a gente faz um HandleError. Então, quando der algum erro, a gente vai chamar esse cara, né? Quando der algum erro no Validation, a gente vai lá e chama esse cara. E esse cara, ele pode fazer o HandleError ali e ele pode soltar um exception no erro, ok? Se fosse um exception, ValidationHandle, ele pode, sei lá, emitir algum tipo de evento, fazer algo, né? Enfim, qualquer coisa que ele queira fazer com o erro que veio, né? No Notification, a gente vai criar uma estrutura que vai executando o HandleError e vai gravando, né? Guardando ali com ela esses erros, né? E aí depois a gente consegue verificar se tem erro, verificar se não tem, ok?

**[01:31]** Então vamos lá. Eu vou criar uma nova classe aqui, que já vai ser uma classe concreta, que vai implementar esse ValidationHandler, né? Então eu vou criar aqui, Add Class, que vai ser o NotificationValidationHandler. É um ValidationHandler que implementa o padrão Notification, ok? Ele vai ser público mesmo? Pode ser público. Vou remover aqui essa galerinha. E aí ele vai implementar a nossa ValidationHandler. Então, uma vez que eu fiz isso, ele já vai falar ali, né? Que eu tenho o ErrorHandler pra implementar. Então eu vou colocar aqui.

**[02:16]** E ok, a gente tem o nosso ErrorHandler aqui. Bom, pra gente empilhar os erros, a gente vai precisar, é claro, de um PrivateReadOnly. Ah, exatamente isso aqui. PrivateReadOnly, uma lista de ValidationErrors, né? Que vai ser a Errors. Na verdade aqui eu vou tirar esse cara daqui. Vou acabar criando um construtor aqui pra ele. Constructor mesmo. Ah, mas isso, deu certo. Esse cara aqui mesmo. E a única coisa que eu vou fazer por enquanto, vai ser nossos Errors. Igual. New. Vish, né? ValidationError. Na verdade eu posso até só dar um New aqui, né? Porque ele já vai saber inferir o tipo que eu estou criando.

**[03:03]** Beleza. Bom, belezinha. Até aqui então. Eu vou estar criando esse cara aqui. MissingTypeSpecification. SpecifyCreatedTypes. Ok. O ReSharper achou melhor especificar, então beleza. Vamos colocar aqui. Está criando a lista. Belezinha. Ok. Então eu já tenho aqui os Errors. Eu posso até dar um... Ah, já é um ReadOnly. Ok. Poderia ser Protected, né? Se... Quem implementasse... Se esse cara... Se eu fosse acabar... Se eu fosse acabar criando aqui uma outra estrutura baseada no Notification, eu poderia pôr Protected, mas a gente não vai criar não. Vai ser Private mesmo. A gente vai... Vai ser apenas ele. Ok?

**[03:48]** E aí, bom. Um jeito de levar para o Unicel, né? Estes Erros. Vai ser um... Public... Public ListErrors. Na verdade, não vai ser ListErrors. Já vai ser um i. ReadOnlyCollection. De ValidationErrors. Que vai ser o Errors. Errors. Então ele vai me trazer o... Errors. AsReadOnly. Ok. E aqui também, eu vou ter... Um... Um método, né? HasErrors. Que vai ser... Public. Em booleano.

**[04:35]** Has... Errors. Para a gente verificar se a gente tem erros ali. E aí esse HasErrors vai me retornar... O... Falso, né? Se acaso o Errors aqui... Errors. IsNotNull. E... Errors.Length. Erros.Length ou .Count? Vamos ver. .Length. Engraçado, ele está mudando para Count. Maior que zero. Na verdade, eu acho que é Count realmente, mas... Estranho que ele... Count. Ok. Se o Count for maior que zero, né?

**[05:21]** Ele vai retornar. Bom, aqui ele está falando que não precisa se preocupar porque não vai ser Null, né? AlwaysTrue, porque ele não é Nullable. Mas apenas para a gente, né? Garantir. Na verdade, não precisa se preocupar porque ele não vai ser Null, né? SempreTrue, porque ele não é Nullable. Mas apenas para a gente, né? Garantir. Na verdade, ele não precisa, né? Ele realmente nunca vai ser Null. Então, bom. Se tiver algum erro, né? O HasErrors vai trazer True. Ok? E aí, aqui no Errors, a gente consegue pegar os erros. E, enquanto isso, né? O nosso HandleError vai adicionar esse cara aos erros, né? Então, vai acabar fazendo isso aqui. Errors.Add. E aí, vai adicionar aqui o Error. Ok? E, bom, belezinha.

**[06:08]** Acho que a estrutura base do nosso NotificationValidationHandle vai ser essa, né? Eu vou ter aqui uma lista com os ValidationErrors. Então, vou colocar aqui no Errors. Também vou ter um ReadOnlyCollection, que vai ter os meus erros, né? Quando eu quiser pegar os erros. Eu vou ter um método HasErrors para eu verificar se tem erro, né? E eu também vou ter... Bom, no meu construtor... Inclusive, eu vou passar o construtor para cima aqui. Faz mais sentido, né? No meu construtor, eu vou ter... Eu já vou iniciar o Errors aqui, como uma lista vazia. E aí, eu dou um Add, sempre que der um HandleError, né? Que vier um erro, eu dou um Add. E, ok.

**[06:53]** Essa é a nossa estrutura aí do NotificationValidationHandle. Ok? A gente vai ter aqui, então, os erros, né? A gente vai pegar esses erros por fora. A gente vai ter a propriedade Errors aqui. Para a gente também adicionar. Vai ser lá no HandleError. E a gente vai ter um HasError, só para a gente verificar. Esse cara vai ser público. Esse cara vai ser público também. Esse cara vai ser privado. Ok, né? O nosso NotificationValidationHandle aqui. Beleza. Público também, nosso construtor. E esse carinha público também, né? Conforme a nossa classe abstrata manda. Então, beleza. Nessa aula aqui era isso, né? A nossa implementação aí do NotificationValidationHandle. E na próxima aula, a gente parte, de fato, para o nosso Video Validator. Beleza? Muito obrigado por estar comigo mais uma aula. E até a próxima. Abração. Valeu.

---

← [Implementando as estruturas bases da Deferred Validation](../m15-domain-video/f336-m15-a09-implementando-as-estruturas-bases-da-deferred.md) · [Implementando o VideoValidator](../m15-domain-video/f336-m15-a11-implementando-o-videovalidator.md) →
