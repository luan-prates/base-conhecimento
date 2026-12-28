---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain video"
aula: 8
titulo: "Primeiro teste do Video Validator"
duracao: "07:32"
status: transcrita
conteudo_id: 9499
video_id: "651bd2b6-71c6-4697-afe9-f96066e265af"
temas: []
---

# Primeiro teste do Video Validator

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain video](f336-m15-domain-video.md)

← [Primeiro teste do agregado Video](../m15-domain-video/f336-m15-a07-primeiro-teste-do-agregado-video.md) · [Implementando as estruturas bases da Deferred Validation](../m15-domain-video/f336-m15-a09-implementando-as-estruturas-bases-da-deferred.md) →

## Transcrição

**[00:00]** Opa, fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E, bom, agora a gente vai trabalhar um pouco aí com a parte de validação, né? Conforme eu falei, a gente vai usar um outro estilo de validação, que vai ser o Deferred Validation, que o Valgar não traz no livro da capa vermelha, no DVD, implementando o DVD, né, da capa vermelha, que é bem massa, bem massa. A gente vai seguir a risca ali, o que ele traz. Então, vai ser bem legal de lidar com essa validação, né? Vai ser um exemplo bem prático da teoria que ele traz ali pra gente, que é muito massa. Então, bora lá. A gente tem aqui já o nosso vídeo. Vamos lá nos testes dele. Ok? E aí a gente tem aqui, né, o vídeo teste. Ok, até aí tudo certo. Bom, tudo belezinha?

**[00:45]** Aqui na mesma pastinha, a gente cria um outro cara, então, que vai ser o nosso Video Validator. Video Validator Test, na verdade, né? Então, vamos lá. Video Validator Test. Ok? Video Validator Test. Esse cara, ele não precisa imprimir pra nada aqui. Ele vai ser público. Public. Vou remover esses carinhas aqui. Aqui, a gente pode colocar naquele Collection. Então, eu vou usar mesmo a Fixer pra ambos. Collection. Vídeo Teste Fixer, belezinha. Vamos trazer aqui. E aí eu vou criar aqui. Vamos ver se o Copyright nos ajuda. Video Teste Fixer, ok. Ele já criou bastante coisa legal aqui pra gente.

**[01:32]** Vamos apagar aqui só pra ver se ele vai criar certinho aqui. Eu acho que a parte de validação ele não cria. Vai lá no Domain. Video Validator, Validators. Até aqui ele realmente soube certinho o que a gente precisava. Return Value when Video is Valid. É exatamente o que a gente vai criar mesmo. Retornar Valid quando o vídeo for Valid. Então, ok. Bom, e pensando, então, ali que o ValVar não traz, a gente tem alguns Building Blocks, eu diria assim, da validação que o ValVar não traz. A gente tem o Validation Handler, que é o cara que vai validar. A gente também tem o... Perdão, a gente tem o Validator, que é o cara que vai validar. Validation Handler, que é o cara que vai dar conselhos da validação. E aí a gente tem as interfaces. E aí a gente vai caindo para a implementação concreta ali.

**[02:21]** Que a gente vai ficar mais claro na hora que a gente for implementar. Aqui no teste talvez fique um pouco abstrato ainda, mas já já a gente vai implementar e vai ficar bem mais claro. Então vamos lá. Primeira coisa que eu vou precisar vai ser um vídeo, um vídeo válido. Então eu vou vir aqui. Vídeo. Verdade, Value de Vídeo. Value de Vídeo. Igual, né? E eu trago a nossa fixture. Fixture. Get Value de Vídeo. A gente não tem, a gente vai implementar ela já já. Ok, uma vez que eu peguei o Get Value de Vídeo, eu vou pegar o Vídeo Validator. Realmente vai ser isso aqui. Vídeo Validator. New. Vídeo Validator. Ah, porém aqui eu vou precisar primeiro do meu Handler também. Var. Notification. Validation.

**[03:09]** Handler. Vai ser igual a New. Notification. Validation. Handler. Ok, isso mesmo que a gente vai precisar. E aí pra esse cara, pro meu Vídeo Validator, seguindo bem ali pro Valgar atrás, ele vai receber. Opa, não é vídeo não. É o vídeo, né? Ele vai receber o Vídeo. Value de Vídeo. E vai receber também o nosso Handler de Notificações. Que poderia ser um Handler de Exception, outros Handlers, mas a gente vai trabalhar com Notificação aqui, ok? Belezinha, então criei ele. O que eu preciso fazer agora? O que eu preciso fazer é, já que esse é um Objeto Válido, eu vou vir aqui, Vídeo Validator, aí aqui já vai ser realmente a parte do Action, né? Do Act, na verdade, né? O Arrange, Act e depois o Assert.

**[03:54]** Então aqui no Arrange a gente já fez, aqui é o Rect, o Rect vai ser apenas o Validate. Eu vou chamar o Validator e vou chamar o Validate nele, né? Ok? E aí, uma vez que ele validou, eu vou vir aqui e verificar a nossa notificação. Notification Validation Handler isValid. Na verdade, acaba que eu não vou ter o isValid, eu vou ter o Errors, né? Então aqui vai ser o Has, Errors, Should be False, tem que ser False, né? Não vai ter erros. E também, meu Notification Handler, .getErrors, getErrors, should have length zero.

**[04:47]** Não tem nenhum erro, né? Porque a validação não deu nenhum erro, então ela tem que retornar com haveLength zero. Ok? Bom, perfeito, perfeito. Eu poderia, igual o Compiler que me indicou aqui, também criar um isValid? Poderia, mas na verdade eu verifico, pô, tem erros? Tem, então deu erro. Se não tem erros, é porque está vazio. Mas eu poderia criar um isValid também, talvez seja um teste legal. Mas aqui eu vou seguir bem o que o Valverdon traz, e ali no dele não tem, né? No exemplo que ele está no livro, então eu vou seguir estritamente o que ele traz. Ok? Beleza, então, nosso teste em tese vai ser esse, mas aqui tem algumas coisinhas, né? Primeira coisa é o getValidVideo, que ainda é na parte do teste. E aí, essas outras partes que são implementação, a gente faz na próxima aula.

**[05:32]** Mas vamos fazer o getValidVideo. Esse getValidVideo aqui, a gente pode pegar, até mesmo, o que a gente já tem aqui, né? A gente tem o title, description, o ano de lançamento, etc. Então, eu posso, na verdade, fazer exatamente isso aqui. Vou vir aqui, né? Vou fazer ele, pedi pra ele implementar. Criar o método. Ok, criou o método aqui. E aí, eu vou fazer isso aqui, então. Beleza. Deixa eu só ver se ele vai saber de onde pegar. Catálogo, aí depois o catálogo seria domain. Domain. Vamos ver se ele consegue achar.

**[06:18]** Não. Domain Entity. Vídeo. Ponto. É, realmente ele não conseguiu achar. Então, vamos fazer assim. Domain Entity aqui, novamente. Aí, eu venho aqui. Using forCycle.codeFlix CodeFlix catálogo catálogo.domain ponto. As nossas Entities. Ok. E aí, esse carinha aqui eu chamo de Domain Entity, né? Eu dou um alias, Domain Entity, pra esse cara. E aí, ok, agora ele achou o vídeo aqui e já sabe criar o vídeo certinho aqui pra gente.

**[07:07]** Ok? Então, por enquanto, né, é isso que a gente precisava. Um get value de vídeo. Depois a gente vai trabalhar isso aqui pra ficar dinâmico. Sempre criar textos diferentes aqui. Mas, por enquanto, acho que tá ok. E o que a gente precisa aqui é o NotificationValidationHandler que a gente vai criar e o VideoValidator. Então, na próxima aula, a gente vai entrar a fundo nessa parte aí pra explicar certinho, beleza? Bom, por hora, muito obrigado por estar comigo aqui nessa aula e até a próxima. Abração. Valeu!

---

← [Primeiro teste do agregado Video](../m15-domain-video/f336-m15-a07-primeiro-teste-do-agregado-video.md) · [Implementando as estruturas bases da Deferred Validation](../m15-domain-video/f336-m15-a09-implementando-as-estruturas-bases-da-deferred.md) →
