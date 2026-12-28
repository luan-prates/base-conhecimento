---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Rest API account"
aula: 3
titulo: "Validação com jakarta validations"
duracao: "11:54"
status: transcrita
conteudo_id: 13227
video_id: "7b0807e5-5ef0-426c-9ba0-d05ee8a70ff4"
temas: []
---

# Validação com jakarta validations

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Rest API account](f335-m11-rest-api-account.md)

← [Implementação do endpoint de signup](../m11-rest-api-account/f335-m11-a02-implementacao-do-endpoint-de-signup.md) · [Implementação do signup mediator](../m11-rest-api-account/f335-m11-a04-implementacao-do-signup-mediator.md) →

## Transcrição

**[00:00]** Bom, dando continuidade aqui, a gente precisa agora fazer o nosso teste de validação passar, ou seja, o Spring utilizar os validators que a gente quer, e aí o que a gente vai fazer para habilitar isso nessa versão do Spring? É basicamente vir no build do infrastructure, e a gente até já deu uma boa limpada aqui, não tem quase nada, mas a gente vai ter que trazer um cara novo que é o Spring Boot Starter Validation, e aí ele já vai trazer tudo necessário para fazer validações. Boa, já trouxe, e por si só talvez ele até já funcione, vamos ver, mas é importante a gente configurar aqui um nível a mais de validação que a gente pode.

**[00:53]** Ah não, ele ainda não funciona, então a gente precisa configurar aqui o localValidatorFactoryBin, então localValidatorFactoryBin, new localValidatorFactoryBin. Beleza, então agora vamos executar esse cara, talvez a gente precise desse também, deixa eu ver se preciso desse também. ResolvedValidationFailure, ah não, ele já está validando, beleza, já está funcionando a validação, show de bola, só que ainda não é a validação que a gente quer, a gente quer uma validação mais customizada, uma validação mais bonitinha com 422, retornando uma mensagem mais agradável, então por isso a gente vai customizar os nossos erros através de um Global Reception Handler.

**[02:05]** Então pra isso, pode vir aqui no próprio configuration mesmo, e Global Reception Handler, o nosso Global Reception Handler tem de base, melhor, ResponseEntityReceptionHandler, e a gente vai sobrescrever o NotValid, argument NotValidException, então ele já tem aqui algumas coisas, algumas validações, mas a gente vai sobrescrever ele pra retornar um ResponseEntity.UnprocessableEntity com o body Notification.Create, recebendo aqui o ConvergeError, e x.GetBindingResults.GetAllErrors.

**[03:18]** Vou deixar tudo na mesma linha aqui, eu acho que tudo na mesma linha fica meio ruim, então eu vou deixar assim, Notification.Create, ConvergeError, a gente vai criar esse cara aqui, o Notification recebe um Trouble, beleza, agora aqui a gente vai utilizar do nosso querido, na verdade ele não vai retornar um Trouble, ele vai retornar uma lista de Errors do nosso DomainValidationError aqui, error, beleza, que inclusive esse cara a gente até poderia renomear tá gente, pra sei lá, ValidationError, só pra não confundir com, na verdade eu não vou renomear, vou deixar como Error, mas eu recomendo que renomeie, porque eu vejo que dá muito problema com os alunos, porque eles importam, eles acabam não especificando que precisa importar dessa classe, e por padrão eu já vou usar esse, e aí dá pau na hora de executar, mas deixa isso pra um outro, depois eu faço isso no background, mas recomendo mudar, pode ser ValidationError, ValidationError, enfim, um nome mais agradável.

**[04:37]** O que a gente vai fazer aqui então, ao errors.string.map e new Error, basicamente e.getField, então aqui vai ser FieldError, e, FieldError é e, deixa eu só encapsular aqui, .getField, para o primeiro campo, na verdade a gente só tem a mensagem aqui de erro, então a gente pode adicionar aqui, Property, e aí basicamente, inclusive pra não falhar, não quebrar o que já existe usando esse cara, .getFieldError, .getFieldError, .getFieldError, .getFieldError, .getFieldError, .getFieldError, .getFieldError, .getFieldError, .getFieldError, .getFieldError, .getFieldError, .getFieldError, .getFieldError, .getFieldError, .getFieldError, .getFieldError, .getFieldError, .getFieldError, .getFieldError, .getFieldError, .getFieldError, .getFieldError, .getFieldError, .getFieldError, .getFieldError, .getFieldError, .getFieldError, .getFieldError, .getFieldError, .getFieldError, .getFieldError, .getF Opa, ainda, ainda falhando, account id, opa agora ele passou sem validar, como assim firstname

**[09:20]** not blank ao invés de not empty, vamos lá, de novo, de novo, de novo, será que ele não faz o trim, possivelmente ele não faz o trim então em, deixa eu ver, firstname property must not be blank, ah não, agora tá certo, tá certo, firstname, vamos lá ver o que que tá falhando aqui ó, firstname, opa a gente inverteu ali em ó, lá no nosso global exception handler a gente inverteu esses dois caras, primeiro, vamos colocar então aqui primeiro é a property e depois é a message, agora vai, preciso parar de falar agora vai como não vai, beleza, message must not be blank Ah tá, e eu usei o empty na verdade, must not be blank, firstname must not be blank, ah tá, uma coisa que a gente tem que ajustar lá é o seguinte ó, como aqui a gente tem o field, .getField, vamos colocar aqui esse cara numa variável e concatenar esses dois, ou melhor, não necessariamente né, vamos deixar assim, então ó, firstname must not be blank

**[11:04]** isso aqui depois vocês podem customizar como quiser, tá bom gente, não precisa necessariamente ser assim, acho que assim é mais fácil pra você ter um frontend, porque daí ele só vai buscar por property, property firstname e coloca a mensagem must not be blank, ele vai aparecer lá debaixo do campo, ao invés de firstname must not be blank, então assim fica um pouco mais fácil mas é isso, então tá vendo, passou, agora recomendo que vocês façam esse mesmo teste pra todas as propriedades aqui, e o nosso teste aqui de cima também passou né, vamos executar ele de novo, pra garantir que continua bom e show de bola, então temos a nossa implementação funcionando, agora a gente precisa implementar o nosso mediator, então até a próxima

---

← [Implementação do endpoint de signup](../m11-rest-api-account/f335-m11-a02-implementacao-do-endpoint-de-signup.md) · [Implementação do signup mediator](../m11-rest-api-account/f335-m11-a04-implementacao-do-signup-mediator.md) →
