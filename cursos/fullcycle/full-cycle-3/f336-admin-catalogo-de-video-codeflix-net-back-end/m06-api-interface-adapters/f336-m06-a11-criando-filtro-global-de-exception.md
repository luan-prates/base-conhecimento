---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "API - Interface Adapters"
aula: 11
titulo: "Criando filtro global de exception"
duracao: "24:56"
status: parcial
conteudo_id: 7989
video_id: "35ac9c7c-1046-4807-a754-097ae4771a15"
temas: []
---

# Criando filtro global de exception

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [API - Interface Adapters](f336-m06-api-interface-adapters.md)

← [Criando filtro global de exception](../m06-api-interface-adapters/f336-m06-a10-criando-filtro-global-de-exception.md) · [Teste buscar categoria pelo id](../m06-api-interface-adapters/f336-m06-a12-teste-buscar-categoria-pelo-id.md) →

## Transcrição

> A legenda da plataforma termina em 14:56 de 24:56. O restante está pendente.

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo e muito bem-vinda a mais uma aula. E, bom, nesta aula a gente vai prosseguir com a implementação, né? A gente fez aqui já o nosso teste de quando o Daewoo, ele não está passando ainda, né? Porque quando o Daewoo está chegando aqui, uma exception toda de mau jeito, né? A própria exception, o stack tracing dela, não é isso que a gente quer, ok? Então, vamos lá, então. Vou vir aqui no solution, né? Solution Explorer. Vamos aqui na nossa API, e a gente vai ter um carinha aqui na nossa API. A gente vai criar um filters aqui por fora. Vamos lá, add, folder, filters. A gente vai estar criando um filtro aqui, que vai ser um filtro global de exceptions. Então, vai ser um class.

**[00:46]** Bom, aqui eu posso dar o nome que eu preferir, né? Você dá o nome que você preferir. Eu chamo de API GlobalExceptionFilter. GlobalExceptionFilter. Esse carinha, ele vai implementar o iExceptionFilter. iExceptionFilter. Vamos fazer ele aí de própria subnet com o rmvc. Beleza. Está aí, está reclamando porque precisou a gente implementar. Vamos implementar. A interface é essa. ExceptionContext recebe um context. E aí dá um throw aqui no nosso implementer. Na verdade, a gente vai fazer o que a gente precisa fazer aqui dentro. Não precisa mais dar o throw. E aí ele também, ele entra na... A gente faz a injeção de dependência igual a gente faz a injeção de dependência de outras maneiras.

**[01:34]** Então, a gente vai fazer a injeção de dependência aqui de um carinha, só para a gente saber se está em ambiente de desenvolvimento ou não, que isso vai ser importante para a gente daqui a pouco. Ok? Vou fazer com o setor, né? Que é o construtor. Mas primeiro eu vou fazer um private readonly. Na verdade, vai ser um ehostenvironment, na verdade. E aqui eu vou colocar o underline env. Beleza. E aqui eu vou receber esse cara. Environment. Env. E aí eu vou fazer underline env. Underline env. Igual o... Na verdade eu esqueci aqui, né? Underline env igual a env. Para pegar o environment.

**[02:20]** Perfeito. E bom, o que a gente vai fazer aqui quando a gente pegar um exception, né? Conforme eu falei, a gente vai trabalhar com o nosso problem details, né? var details igual a new problem details. Do próprio .NET. Opa. Do próprio .NET. Opa. New problem details. Beleza. E a do próprio .NET Core MVC também. Beleza. Instance o cara. Então, o que eu vou fazer? Eu também preciso da exception aqui, né? Então, var exception vai ser igual ao nosso context.exception. Aqui eu pego a exception. E beleza. Depois da exception, o que eu posso fazer aí? É bom colocar o...

**[03:09]** Verificar o tipo de exception, na verdade, que veio, né? Então, eu vou fazer aqui. If exception. Na verdade, type of. Type of. Perdão. Exception.getType, né? If exception.getTypes. Por igual a... Ou até eu posso dar o exception is, né? If exception is. E aí eu passo aqui a nossa exception de validação da entidade. É a nossa... EntityValidationException. Bom, se ela for uma EntityValidationException, a gente entra aqui.

**[03:55]** Caso contrário, aí por enquanto, a gente deixa ele mandando 500, né? A gente coloca como 500 aqui. Beleza? Aí o que eu vou fazer aqui vai ser, bom... Caso ele seja um EntityValidationException mesmo, eu vou tratar ele como esse cara. Então, eu vou colocar aqui o nosso... var exception igual a exception is esse cara. Aí eu vou colocar um... ex aqui. Vamos colocar. Exception. Cache. Cache? Ah... Bom, vamos pensar aí o que a gente pode chamar.

**[04:40]** Porque, bom, aqui eu vou passar ele como... Na verdade, exception a gente tem, né? Vou colocar ex por enquanto, vai. Aqui, apenas para eu ter a exception já feito cache para esse tipo aqui, né? Então, vou colocar exception as tal. E aí eu já consigo usar esse cara, né? E aí o meu details. O nosso type. Na verdade, vamos... Nosso title primeiro, né? Nosso title vai ser igual a... A gente já havia colocado. One or more validation errors ocurred. Ok. Um ou mais erros de validação aconteceram aí.

**[05:25]** Details também. Details.status. Nesse caso aqui, a gente pode colocar o status, né? Que é o... Que é o nosso 422, né? Então, vou colocar aqui. Vai ser o httpstatus. httpstatus. httpresponsestatus. Status? Não. httpresponsestatus. httpstatuscodes?

**[06:10]** Acho que é statuscodes, né? Statuscodes. Statuscodes, isso. Bom, statuscodes aqui. Eu posso pegar o statuscodes unprocessable, né? Então, vai ser... O que vai ser aqui? Unprocessable. É o 422. 422. Unprocessable. Mas só colendo agora tá diferente, né? Vamos lá no nosso teste só pra gente ver. Porque no teste qual que eu usei? httpstatuscodes. Na verdade, eu poderia ter usado o statuscodes aqui. Que é bem mais descritivo, né? Já vem o código ali junto também. Vamos ver. Isso. Statuscodes. Ok.

**[06:57]** 422. Unprocessable. Beleza. Nosso status tá belezinha. Esse cara aqui. Ele é um inteiro também, né? Então, a gente já nem precisa fazer o cache aqui. Já é um inteiro mesmo. Perfeito. E o details. Details. .details mesmo? Details.details, na verdade. Vai ter a mensagem do exception, que é a mensagem que veio. Que é o que a gente já quer, né? Perfeito. Bom, até aqui eu acho que tá tudo certo. Vamos ver o que ele fala aqui. Maybe no here. Bom. Ok. Aqui a gente... Na verdade, ela não vai ser no aqui não. Esse chegou aqui é porque veio um exception realmente. Então, a gente manda esse carinha aqui.

**[07:43]** Beleza. Bom, então eu tenho o title. Tenho o status. Tenho o detail. Ah, eu também iria colocar, né? O que eu havia falado. Details.type. E aí vai ser... No type eu vou até colocar esse mesmo carinha aqui. Unprocessable entity. Perfeito. E bom, caso contrário aqui, se não for esse exception. E aí, na verdade, a gente vai fazer alguns ifs aqui dos outros exceptions que a gente foi trabalhar. E se não for esses caras, aí a gente traz o último cara. Que vai ser... Eu pego a exception aqui. Na verdade, nem precisa pegar a exception. Deixo a exception como exception mesmo aqui.

**[08:29]** E aí o title vai ser... Um erro inesperado, né? Ocorreu. Unexpected error occurred. Ok. Um erro inesperado ocorreu. Status code tal. Aí o type aqui... Bom, eu não consigo pensar em um cara assim. Vamos por unexpected, né? Unexpected, porque esse aqui realmente não vai estar nem mapeado. Unexpected error. E aqui a gente manda a mensagem.

**[09:16]** Aqui não tem o exception, né? A gente não tem o x, na verdade. A gente deixa aqui a exception. Ok. E beleza. Bom, aqui eu acho que está tudo certo. Bom, se veio um antivalidation error, a gente manda bala nesse cara. Se não veio um antivalidation, veio alguma coisa que a gente tentou esperar, a gente manda esse cara. E aqui, por fim, eu vou precisar fazer alguns carinhas. Que vai ser o... Por exemplo, o context. Nosso context ali, na verdade. Context. HttpContext. Response. StatusCode. Vai ser igual. StatusCodes. Na verdade, muito, né? Vai ser igual ao nosso details e status.

**[10:02]** Details e status. Ok. Está reclamando aqui, né? Que ele precisa converter. Caracterbase convert type Int to Int. Vamos então só... Ah, saquei. Vou ter que passar aqui, né? Vamos falar que ele é um Int sem ser Nullable. E aqui, provavelmente, ele vai reclamar. Vamos ver. Se não reclamar, a gente deixa assim. Beleza. Deixa assim, então. A gente também tem que passar o result aqui. Context.result. .result. Vai ser igual ao new result object. Object. E aqui a gente passa o nosso objeto aí. Result object.

**[10:47]** Na verdade, é object.result. Object.result. E aqui a gente passa o nosso details. Details. Ok. E, bom, ok. HTTP.Context.Response.Status. Ok. Result. Belezinha. E, por fim, a gente só avisa para o nosso contexto que a nossa exception. Exception. Handling, né? Já foi... A gente já agiu aqui com essa exception. Para ele não precisar fazer mais nada ali após. Então, ok. É isso aqui. Algo legal da gente fazer também. Por isso que a gente pegou o .shame ali. É if. Underline. If. Development.

**[11:33]** Se a gente tiver em ambiente de desenvolvimento, a gente vai fazer o details. E o details, ele traz aí para a gente as extensions dele, né? Que são para a gente colocar mais detalhes. Então, se estiver em ambiente de desenvolvimento, a gente vai colocar mais detalhes aqui. Vai ser o stack. Trace. E aí vai ser exception.StackTrace. Ok. Vamos só ver o que ele está falando aqui. Non-invocable member. Ah, tá. Extensions.Edge. Beleza. E, bom, a ideia é isso. Vamos ver se está tudo belezinha. Vamos primeiro buildar esse cara, né? Vou ver aqui o server for explorer. Vou buildar. Está tudo certinho.

**[12:19]** Estando tudo certinho, a gente roda o teste para verificar se realmente está passando. E foi bem legal. Ah, eu gosto bastante aí de estar usando o nosso filtro global de exceptions, né? O centralizo, onde eu vou tratar as exceptions ali. Perfeito. Rodou. Vamos lá e vamos tentar rodar nosso teste, então. Nosso teste não havia passado. Vou tentar rodar. Bom, parece que ele falhou, né? Vamos ver o que houve aqui. Ah, claro. Também eu criei, não basta criar. A gente tem que ir lá e registrar no controller. A gente vai lá no nosso configuration, onde a gente fez as configurações do controller.

**[13:06]** Controller configuration. E aqui, add controllers, né? E a gente pode passar um options aqui dentro. Options. E então, a gente pega esse options aqui. Options.filters.add. Por enquanto é só um filter, então a gente não precisa de mais, né? Mas depois a gente cria um corpo para essa função se a gente precisar de mais filters. Type of API Global Como a gente chama mesmo? API Global Exception Filter. Exception Filter. Ok. Fazer assim. Ok, agora adicionamos aí o nosso filter global de exceptions.

**[13:54]** Agora sim, a gente tenta novamente aí. Opa, agora passou. Agora realmente ele esperava que desse exceptions e foi o que me trouxe, né? Trouxe as exceptions. Minto, né? Não esperava que desse exceptions. Então, tá passando aí. Tá belezinha. Fizemos o nosso filter global de exceptions, que na verdade é a tratativa global dos exceptions que der. Tá aí, tá rodando. Belezinha. E na próxima aula a gente parte para os próximos casos aí, para os próximos endpoints. Porque o endpoint agora, então, de criação de categoria, bom, a gente fez a categoria de categoria. A gente fez a categoria de categoria.

**[14:44]** Bom, a gente fez a criação da categoria quando cria e a gente testou também quando dá erro. Então, tudo certo. Beleza? Agora sai para os próximos passos. Obrigadão por estar comigo mais nesta aula e até a próxima. Abraço.

---

← [Criando filtro global de exception](../m06-api-interface-adapters/f336-m06-a10-criando-filtro-global-de-exception.md) · [Teste buscar categoria pelo id](../m06-api-interface-adapters/f336-m06-a12-teste-buscar-categoria-pelo-id.md) →
