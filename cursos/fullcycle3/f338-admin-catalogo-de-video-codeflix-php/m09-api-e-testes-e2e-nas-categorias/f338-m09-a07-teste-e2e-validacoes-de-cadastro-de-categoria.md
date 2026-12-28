---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API e testes e2e nas categorias"
aula: 7
titulo: "Teste e2e validações de cadastro de categoria"
duracao: "11:02"
status: transcrita
conteudo_id: 7859
video_id: "a0f1108d-416f-4c28-8b60-da0e8b91ddf8"
temas: []
---

# Teste e2e validações de cadastro de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API e testes e2e nas categorias](f338-m09-api-e-testes-e2e-nas-categorias.md)

← [Teste e2e listar categoria existente](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a06-teste-e2e-listar-categoria-existente.md) · [Teste e2e cadastro de categoria](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a08-teste-e2e-cadastro-de-categoria.md) →

## Transcrição

**[00:00]** Agora, então, nós vamos fazer o nosso teste de IndicuEngine no nosso metastore do controller. Não exatamente no metastore, mas na ação de cadastrar uma nova categoria, utilizando novamente o metastore do controller. E é exatamente o que a gente vai fazer agora. E tem alguns bugs que a gente tem que pegar neste teste. Então, vamos lá abrir o nosso teste de teste. Teste de IndicuEngine. Aqui no final vamos escrever o método para testar a nossa ação de cadastrar, que é o nosso TOR. E a gente tem que fazer dois tipos de testes aqui. O primeiro teste, onde eu vou passar, por exemplo, não vou passar dados, eu quero validar se está retornando, se está realmente validando.

**[00:55]** E depois a gente tem que fazer o cadastro real, onde eu vou passar dados reais para realmente passar pela nossa validação. Inclusive, a nossa validação falta implementar ela, é importante a gente fazer este teste para pegar isso. E tem que pegar estes dois cenários. Então, falhando o cadastro e o outro passando. Então, eu vou testar agora as validações. A request agora é do tipo POSTJSON. O nosso endpoint é justamente este aqui, o endpoint mesmo. E a gente precisa passar, veja aqui no POSTJSON, o primeiro parâmetro é o RL, o segundo é o BUNNY, ou seja, os dados da request, que é o payload que a gente vai mandar, e o terceiro opcional são os readers.

**[01:46]** Talvez eu queira mandar um reader específico, aí você manda no terceiro parâmetro. Ou seja, eu quero mandar um reader de autenticação, com autorization, com token reading, enfim. Então, vou colocar uma variação aqui, chamada DATA. São os dados que eu vou passar. Eu não vou passar nada justamente para cair nas nossas validações. Ou seja, eu quero que falhem. Então, é exatamente isso que eu vou testar. Vou armazenar isto aqui em uma variável chamada RESPONSE. Volto a passar aqui o segundo parâmetro do nosso POSTJSON, nosso DATA. E aqui eu vou fazer um RESPONSE. Dá. E o que eu tenho certeza que tem que retornar aqui, que precisa retornar para a gente? Eu quero que o status code seja 422, que falha as validações.

**[02:45]** E o status aqui é um 422. Eu posso passar o 422, ou a gente segue o padrão como a gente fez os outros, pegando aqui o nosso RESPONSE. Faz mais sentido. E aqui a gente pega o nosso HTTP. E é este daqui. POSTJSON EDIT. A gente vê que ele retorna com 422, perfeito. É isso. Vou rodar o teste. Não vai passar. Porque lá no nosso STORE a gente não implementou a validação. Mas tem alguns bugs que eu vou mostrar como a gente pega estes bugs agora. Algumas coisinhas que acabou passando batida. Então, CTRL-ALT-R. Não passou. Veja que tem uma série de erros aqui.

**[03:34]** Inclusive, um dos erros que está dando é um erro de 200. A gente vê que é um erro de 422, que é o que a gente espera do status code. Mas não é só isso. Vamos abrir aqui o nosso CategoryController. Aqui no nosso STORE a gente está injetando o nosso STORE CategoryRequest. E ele vai ficar as validações, ok? ALT-R vai injetar PRO, tem que estar PRO. E aqui no ROWS a gente não definiu as nossas regras. Então, eu vou definir as regras de validação. Então, por exemplo, no campo NAME. O preenchimento é obrigatório, então REQUIRED. A quantidade de caracteres mínima vai ser 3. E a quantidade máxima vai ser 255. Perfeito.

**[04:20]** O que mais que eu vou validar? Eu vou validar aqui o nosso... O próximo ADDESCRIPTION. ADDESCRIPTION, eu defini ela como STRING. Então, o que eu basto é simplesmente passar aqui. Só que o preenchimento da ADDESCRIPTION não é obrigatório. Então, logo eu deixo ele como NULABLE. Ou seja, eu não obrigo a informar ele. Mas, se eu informar, a quantidade de caracteres vai ser 3. E a máxima, como eu defini essa coluna como tipo STRING. Então, eu vou deixar aqui como máxima 255. Perfeito. O mesmo eu vou fazer para o nosso ISACTIVE. ISACTIVE. Também é NULABLE, não é obrigatório informar. Mas, se informar, é do tipo BOOLEAN.

**[05:07]** TRUE ou FALSE. Perfeito. As validações estão OK. Então, a gente implementou mais um ponto que tinha faltado. Mas, se eu voltar aqui no meu teste. Vou CTRL ALT R aqui de novo. Veja que ainda está retornando aqui. A gente está esperando um status de 42, mas retornou um status de 200. E por que isso? O que eu sugiro que você faça? A gente pode utilizar o XDEBUG aqui. Como a gente trabalha com Remote Container, então fica bem fácil utilizar ele. Mas, a gente também pode utilizar o recurso nativo do lar. Eu vou para o debugger. Por exemplo, vou dar um DD para saber se está chegando aqui. Para você ver aqui, eu coloco ROWS. Volto aqui no teste. CTRL ALT R. E veja que chegou lá. Beleza. Então, está chegando a nossa validação. Eu vou aqui.

**[05:53]** Remove. Se está chegando a validação, teoricamente está validando. Então, quando ele valida, e a gente está usando um request do tipo JSON, ou seja, com post.json aqui, passando os cabeceiros certinhos e tudo mais, ele não vai redirecionar. Por exemplo, se eu tivesse uma request web, ele redirecionaria. Fazer um redirect back. Quando eu faço um request JSON, ele simplesmente dá um return, response.json, com os erros da validação. Que é exatamente o que a gente precisa. E por que não está dando certo? Se a gente olhar aqui, vou dar um CTRL. Link no nosso controller. A nossa carta agora é o controller. No metastore. Vamos ver se está chegando aqui. O importante é esse debug. Veja que não chegou.

**[06:39]** E ele continua me retornando status 200. Aí você pode se pensar, por que não está chegando? Você está validando certinho, não está redirecionando e nada. O motivo é uma falha de implementação que a gente fez. Porque, pense o seguinte, toda vez que estoura um exception aqui, no caso um exception de validação, aonde vai essas exceptions? Lá, no nosso kernel de exceptions. Ou seja, estamos escrevendo de app, exceptions, nosso renderer. Então tudo cai aqui. E por que não estourou essa exception? O que você pode fazer? Vem aqui, dentro de renderer, onde passa todas as requests. A gente pega aqui, nossa exception que foi estourada, só para ver se está chegando aqui. Estourou. Veja que caiu lá.

**[07:25]** Olha, a gente já está chegando onde está o problema. Então, por que está chegando aqui e por algum motivo não deu certo? Se a exception for do tipo notFoundException, a gente fez um tratamento. Se for do tipo EntValidationException, a gente fez um tratamento. E se for outro tipo, a gente não fez nada. Se você olhar aqui no teste nosso, no .j, se você rolar aqui para cima, até encontrar onde está o teste, a exception que gerou. Enfim, tem muita coisa, muita informação. O que eu vou fazer? Eu já sei que está chegando aqui. Então o problema logo está aqui. Como eu não fiz um tratamento específico para outras exceptions, apenas para essas duas, onde está o problema? Então o que a gente pode fazer?

**[08:11]** Usar aqui um return e chamar o parent, ou seja, para tratar as outras exceptions como tratava antes. Eu faço um parent, chamo o método render, o primeiro parâmetro a gente passa a request, e o segundo parâmetro o próprio exception. Foi isso. Dessa forma eu continuo tratando também as outras exceções. Não só essas duas aqui. Fiz isso. Resolvo esse problema. Entro no .otr, saí, vou lá, veja que pegou. Veja como não passei o name, ele retorna outra mensagem, que é a mensagem de Foo, inclusive a gente pode validar as mensagens, tudo mais, tem como validar tudo isso, a esse nível.

**[08:57]** E a gente pode, inclusive aqui, deixa eu ver se dá tempo, validar essa estrutura. Então quero verificar se retorna um errors ou um name. Posso validar essa estrutura. Name maintenance array. Então, veja que o status agora passou, ok, e vamos validar a estrutura. No caso aqui, a gente está validando quando não está passando o name, depois você pode fazer um teste, que é interessante, para ter uma cobertura maior, e só passa um description com a quantidade de caracteres maior do que deveria. Aí você pode validar todos os cenários, todas as opções possíveis, para cobrir o máximo possível. Então aqui eu vou fazer 1 a 7, JSON e estrutura, é este daqui, e a gente passa a estrutura.

**[09:45]** Qual é a estrutura lá? Temos o message, dentro de errors, name. Tem o message, errors, dentro de errors, tem um array, com name. É isso, ctrl alt r, opa, não passou porque a nossa estrutura estava errada, vamos ver aqui, porque, ctrl j, tem erro na prova eclesa, erro básico de principiante. Esqueci o .j, é foda.

**[10:33]** E, voilá, está passando certinho, você validou então todos estes pontos, agora validou o nosso store, quando não passa pelas regulações, e como eu disse, você pode testar diferentes cenários, você pode criar um outro teste aqui, no caso eu estou testando o name, você pode fazer até dentro deste próprio teste aqui, ou você pode fazer um teste onde não passa description, ou passa description com muitos caracteres, com poucos caracteres, para testar todas as possibilidades. É isso aí, e bora para o nosso próximo teste.

---

← [Teste e2e listar categoria existente](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a06-teste-e2e-listar-categoria-existente.md) · [Teste e2e cadastro de categoria](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a08-teste-e2e-cadastro-de-categoria.md) →
