---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Keycloak"
aula: 8
titulo: "Autorização com keycloak"
duracao: "07:53"
status: transcrita
conteudo_id: 11987
video_id: "a17cd1dd-d7b5-4b00-bb7c-d5f98630dffa"
temas: []
---

# Autorização com keycloak

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Keycloak](f339-m19-keycloak.md)

← [Realizando a auntenticação do usuário no keycloak](../m19-keycloak/f339-m19-a07-realizando-a-auntenticacao-do-usuario-no-keycloak.md) · [Corrigir testes após o uso do keycloak](../m19-keycloak/f339-m19-a09-corrigir-testes-apos-o-uso-do-keycloak.md) →

## Transcrição

**[00:00]** Então agora a gente vai justamente trabalhar a questão de autorização do usuário, a gente vai ver se ele realmente tem acesso a esse microserviço. Autenticação já estou aqui, já mostrei na última aula, que realmente já está autenticando, veja se o seu token está certinho, enfim, então agora é a questão de autorização. A autorização podia utilizar aquela própria dinâmica que o próprio pacote que a gente está utilizando aqui permite, mas eu vou fazer de uma forma um pouquinho diferente. Então o que a gente vai fazer? Eu vou criar aqui um guard específico só para isso, no IncidentProviders, no IncidentOffsersProvider, vou criar um novo guard aqui, gate, define, tenho aqui o gate, vou criar esse novo guard, vou chamar esse cara aqui com o nome que eu quiser, então vou chamar ele aqui, por exemplo, de API, tá, vídeo, beleza, na função de callback, aqui na função de callback, aí sim eu passo a nossa avaliação.

**[01:16]** Lembra da coisa que a gente precisa fazer, eu posso pegar o token, então para pegar o token aqui, eu pego o nosso HelperAuth, importo ali, pego aqui o token, o token que usou, e que por hora eu vou simplesmente dar um dd nesse token só para a gente ver o que tem nele, dd nesse token, maravilha. Já utilizei esse carinha aqui, o que a gente vai fazer? Eu vou lá na nossa rota, API, beleza, vou passar aqui o nosso cam, outro middle, cam, e o nome do gate que a gente acabou de criar, API, callback, vídeo, podia ser qualquer nome, podia ser um nome mais simples, beleza, e vamos testar esse cara aqui agora, vou lá no nosso postman, aqui no postman, vou mandar aqui, já expirou esse token, depois a gente aumenta esse lifetime do token aqui, vira um novo token, tá, um ponto legal que eu vou mostrar, vou mostrar aqui ó, é que, se a gente olhar aqui ó, dentro de, o próprio usuário aqui, tem várias formas de a gente ver isso, posso ver por aqui, pelo usuário, então veja aqui ó, vou ver as sessões dele, tem aqui as sessões, ele tem duas sessões, aquele primeiro token que ele gerou, e esse segundo, mostra quando gerou, o IP, a expiração, várias informações, tem aqui as sessões também, você pode ver por aqui, você pode mover a sessão, você pode logar um usuário, você pode controlar tudo o que ele faz aqui,

**[02:57]** enfim, então veja que tem essas questões de sessões aqui no próprio dashboard, eu acho essa dinâmica aqui bem legal, e uma curiosidade que é importante saber, vou copiar aqui o nosso novo token, tem que copiar exatamente como tá aqui, porque se for mudar uma letrinha, ele já não autentica mais, no header desse cara, passo isso aqui, certinho, ó, tem aqui o nosso token, veja que tem todas aquelas informações, beleza, vou botar o nosso código, eu vou dar um JSON encode, decode na verdade, bota aqui, aqui ó, todas as informações que eu preciso, maravilha, então com base nisso aqui, eu já consigo então, trabalhar com essas informações, então aqui a gente já tem o nosso JSON encode do meu token, já tem as informações aqui no formato que eu preciso, vou chamar aqui de Payload, realmente é o Payload, e agora, o que a gente faz aqui no Payload, primeira coisa que eu vou fazer, eu vou pegar, olha só, é importante olhar aqui pra gente ver o que é que tem, eu vou pegar primeiramente esse Helm Access, nós temos essas informações aqui, vou botar aqui, vou criar essa variável aqui, chamada Helm Access, é sério, Payload, Payload,

**[04:38]** Helm Access, se não tiver essa informação, o que é que eu vou fazer, eu vou retornar um NULL, usar o NULL SAFE do PHP só pra evitar problema, beleza, uma vez que a gente tem isso, a gente tem o nosso ROWS, aquela rede de ROWS dentro desse Helm Access, eu vou pegar nosso Helm Access, ROWS, pra pegar todos os ROWS que tá nesse carinha, se não tiver, eu retorno com a rede vazia pra evitar erros, sempre utilizando o NULL SAFE, e por último vou dar um DED aqui no nosso ROWS pra ver se eu realmente peguei esses valores, ROWS, e vamos testar essa brincadeira, tem aqui, uma coisa errada, porque retornou um array vazio, e na realidade ele tem ROWS sim, o que eu peguei errado aqui, deixa eu ver se é o meu Helm Access, é um R mesmo, beleza, é agora sim, trouxe todos, perfeito, a gente tem um array com todas as permissões desse usuário, com todos os ROWS dele, agora basta simplesmente a gente fazer aqui um RETURN, e aqui eu posso usar, por exemplo, um INARRAY, que retorna um TRUE ou FALSE, INARRAY, e eu verifico aqui se tem o API catálogo vídeo,

**[06:19]** vou verificando se ele tem esse papel, esse é o array de ROWS, olha isso e nada mais, aqui já liberou acesso, porque o usuário tem essa permissão, se eu tivesse colocado uma permissão diferente aqui, ele já não permitiria mais acesso, aí ó, essa só não autorizada e deu um 403 FORBIDDEN, perfeito, então com isso a gente fez tanto a nossa questão de autenticação, ou seja, a autenticação já foi feita, e também de autorização, onde eu só garanto que pessoas, que usuários que realmente tenham esse papel, consigam realmente acessar o nosso micro-serviço, se ele não tiver, ele não vai conseguir acessar, então agora o que vai faltar fazer na próxima aula, é corrigir os nossos testes, porque isso quebrou todos os nossos testes, porque agora pra acessar o nosso ZEN DEPOINT, do nosso GraphQL, que ainda não colocamos a autenticação, deixa eu já colocar aqui pra finalizar, no GraphQL tem que passar esses mesmos MIDWARES que eu apliquei aqui ó, então qualquer um vai conseguir acessar ele, eu venho aqui agora, você pode rodar o teste agora, ver que o stress do GraphQL ainda tá passando e não pode passar, vem aqui no GraphQL, e aqui nos MIDWARES, a gente passa aqui, pronto, agora ele precisa estar autenticado e também precisa ter essa permissão, mas a gente garantiu também, que esse acesso autorizado, autenticado é autorizado no GraphQL também, é isso aí e bora continuar.

---

← [Realizando a auntenticação do usuário no keycloak](../m19-keycloak/f339-m19-a07-realizando-a-auntenticacao-do-usuario-no-keycloak.md) · [Corrigir testes após o uso do keycloak](../m19-keycloak/f339-m19-a09-corrigir-testes-apos-o-uso-do-keycloak.md) →
