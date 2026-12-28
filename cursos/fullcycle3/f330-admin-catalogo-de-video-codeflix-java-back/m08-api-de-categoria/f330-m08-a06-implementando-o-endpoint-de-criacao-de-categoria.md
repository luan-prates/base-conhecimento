---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Api de Categoria"
aula: 6
titulo: "Implementando o endpoint de criação de categoria"
duracao: "09:50"
status: transcrita
conteudo_id: 8519
video_id: "c88cee14-55d8-4534-b71f-22a574daff2a"
temas: []
---

# Implementando o endpoint de criação de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Api de Categoria](f330-m08-api-de-categoria.md)

← [Testes integrados do endpoint de criação de categoria](../m08-api-de-categoria/f330-m08-a05-testes-integrados-do-endpoint-de-criacao-de.md) · [Implementando handler de erro global](../m08-api-de-categoria/f330-m08-a07-implementando-handler-de-erro-global.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula anterior a gente começou o teste, fizemos o TDD do teste de criar uma categoria. Então agora a gente vai implementar o nosso create. Vamos lá, a gente declarou o nosso model aqui. Então a gente pode vir aqui no nosso category API e falar que aqui na assinatura do método, agora ele recebe um objeto, ele recebe um JSON chamado input. E como que o Spring faz o bind do JSON que veio no body da requisição para um objeto? Para ele fazer esse bind a gente precisa usar o arroba request body. Com esse request body o Spring vai fazer o bind do JSON aqui para a nossa entidade.

**[00:55]** E é interessante também colocar o arroba valid. É que no caso não vai fazer diferença porque a gente não anotou a nossa propriedade aqui com arroba not null, todas as validações do JavaX e do starter do validation que também a gente nem colocou ainda. Então não vamos precisar pôr, mas é uma opção que normalmente você vê muito nas APIs para já validar o input na camada do Spring. Então colocamos aqui o nosso queridinho, agora a gente vai vir aqui no meu controller, ele está falando que a assinatura quebrou porque realmente quebrou, e a gente vai colocar aqui o nosso input. Então agora a gente está recebendo esse nosso input, já até arrumou a assinatura do método, e aqui a gente pode começar a implementar.

**[01:42]** Então o que a gente precisa fazer? Primeiro de tudo, o nosso querido dis.categoryusecase.execute recebe um comando, e esse comando a gente ainda não tem. Então vamos criá-lo, vamos vir aqui, createCategoryCommand.if, então quem que vai ser? input.name, input.description e input.boolean, ou melhor, isActive ou Active. Só que tem um detalhe, esse comando, o boolean dele, ele é um boolean do tipo primitivo, e classes do tipo primitivo não aceitam nulos.

**[02:33]** O nosso input é um boolean do tipo da classe mesmo, e esse cara pode ser nulo, então a gente tem que fazer essa tratativa. Então, input.active diferente de nulo, input.active, dois pontos true. Agora sim a gente está tratando, então se vier diferente de nulo, a gente vai colocar aqui como o default true, ou seja, ele vai colocar como ativo. Então, final var a command. Show de bola, esse comando a gente vai passar aqui para o nosso caso de uso, o caso de uso de create, e agora a gente precisa tratar o retorno, porque o retorno ele é um either, então ele é um retorno de sucesso ou um retorno de falha.

**[03:28]** Então o que a gente vai fazer aqui, para que vocês consigam ter uma legibilidade boa do que a gente está fazendo, eu vou criar os métodos aqui do fold em uma variável e passar a variável para cá, para que vocês possam ter 100% de compreensão do que está acontecendo. Então vamos lá, quem que é o primeiro cara? O primeiro cara aqui do fold, ele é o cara que recebe notification, ou seja, ele é o cara que se deu alguma coisa errada, ele é o left mapper. Do contrário, o segundo método é o right, que é o cara que recebe então um category output, que é esse cara aqui, createCategoryOutput, que é o caso do right mapper. Então o fold, ele recebe os dois, então a gente vai declarar aqui, final function de notification para response entity de interrogação, e aí esse cara vai se chamar onError, e ele é igual a notification e a implementação.

**[04:39]** E que implementação que vai ser? responseEntity.onProcessAbleEntity.body passando notification, ou até para ser mais syntax sugar ainda, daria para ser algo assim, a gente não declara notification e passa direto como um method reference. Então tá vendo? Se vier erro, a gente já vai devolver um onProcessAbleEntity direto. Apenas para legibilidade eu vou voltar ao jeito que estava, mas vocês podem fazer desse jeito também. Agora, se vier um function, se vier o nosso createCategoryOutput, ele vai retornar um responseEntity.onProcess, e aí ele vai ter aqui o nosso output, e a gente vai retornar simplesmente um responseEntity.created.

**[05:44]** E o created, ele recebe um uri.create, e é basicamente aquele cara lá, categories mais output.id.value, e aí a gente simplesmente chama o build aqui, porque a gente não precisa nem retornar um body. A gente vai retornar direto o location desse cara criado, e do contrário, a gente também poderia retornar o body perfeitamente. Só tem um detalhe aqui, a gente está retornando o nosso categoryId aqui, vamos alterar esse cara para uma string, porque a gente não precisa devolver a entidade categoryId, o categoryId vai ficar lacrado dentro.

**[06:38]** E aí a gente retorna aqui uma string, cadê, cadê, cadê, nosso controller, show de bola, então esse cara aqui a gente retorna a id direto, e aí aqui a gente vai retornar o output direto. Beleza, então declaramos o onError e o onSuccess, agora a gente vai passar para o fold, onError, onSuccess. E show de bola, o nosso método create está criado, chamando o nosso caso de uso aqui, só tem um detalhe, aqui está indiferente. Agora vamos lá para o test que criamos, então categoryApiTest, aqui a gente mudou né, porque não é mais o id, é só a string direto, show de bola.

**[07:24]** Agora vamos rodar o nosso teste, então run, simplesão, opa, ah tá, aqui a gente não tem mais o getValue, só vamos corrigir isso aqui, porque antes era o categoryId e agora não é mais né, agora é direto o id. Então executando o teste, e ele passou, tá vendo, deixa eu entender aqui, eu vou mostrar os que passaram, e ele já passou aqui a categoria mais assistida, como ele printou né, que a gente colocou o print, então ele mostra o que foi enviado, description, isActive, e ele mostra o que foi retornado, tá vendo, o id, o location, então além disso a gente pode colocar aqui também outras verificações, então por exemplo, jsonPath, aqui, barra id, equalTo, vou usar o do matchers, do hamcrest.equalTo, 1, 2, 3, eu vou usar estático aqui, então a gente também verifica o json, e a gente também pode verificar outros caras, como por exemplo, contentType, content, deixa eu ver se não tem um contentType aqui, não, então contentType, e a mesma coisa que esse cara aqui, só que a versão string dele, então application.jsonValue, então isso tudo a gente pode acertar também, que ele já vai verificar pra gente, vou mudar o teste pra garantir que continua funcionando, e agora a gente já acertou bem mais coisas né,

**[09:10]** por legibilidade também, a gente pode colocar cada um desses caras aqui em um andExpected tá, eu normalmente gosto de fazer assim, eu ponho cada um deles num andExpected isolado, eu não gosto de deixar ele solto assim, a andExpected all sabe, mas é indiferente, então tá vendo, ele fica aqui juntinho, tudo do mesmo lado, andExpected status is created, andExpected header ele fica um pouco mais semântico né, diz mais né, então é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes integrados do endpoint de criação de categoria](../m08-api-de-categoria/f330-m08-a05-testes-integrados-do-endpoint-de-criacao-de.md) · [Implementando handler de erro global](../m08-api-de-categoria/f330-m08-a07-implementando-handler-de-erro-global.md) →
