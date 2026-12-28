---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Segurança e boas práticas"
aula: 8
titulo: "Gerando CSRF Token"
duracao: "10:28"
status: transcrita
conteudo_id: 15812
video_id: "70cc8e4d-b9f2-49f8-96e2-96a562150de9"
temas: []
---

# Gerando CSRF Token

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Segurança e boas práticas](f428-m09-seguranca-e-boas-praticas.md)

← [Simulando ataque CSRF](../m09-seguranca-e-boas-praticas/f428-m09-a07-simulando-ataque-csrf.md) · [Testando proteção anti CSRF Token diretamente na API](../m09-seguranca-e-boas-praticas/f428-m09-a09-testando-protecao-anti-csrf-token-diretamente-na.md) →

## Transcrição

**[00:00]** Vamos começar a trabalhar com a proteção do CSRF pelo lado back-end. Então, o que nós temos que entender é que tipo de aplicação nós temos. Se é uma aplicação convencional, multi-page application, que bate do lado do servidor, nós vamos fazer a proteção de uma forma. Agora, para o caso de um SPA como esse que a gente tem aqui, a proteção se dá de outra maneira. Mas a proteção primordial do CSRF, vamos supor que eu tivesse ali uma página de cadastro de alguma coisa. Vamos até colocar um board pelo menos aqui. Então dentro do formulário, além dos campos quaisquer que eu tivesse, pode ser até o formulário de envio de e-mail, nós teríamos um input type hidden, que o nome dele poderia ser qualquer coisa, mas normalmente ele se coloca algo assim, csrf com esse underscore, para falar que não é um campo que a gente vai lidar ali com as informações de negócio, e aqui o valor já vem com um valor que o servidor já vai determinar.

**[01:13]** Poderia ser até esses templates em engine que tem umas funções que eu consigo, sei lá, fazer algo desse tipo assim. Então esse valor já vem o meu servidor renderiza esse HTML já com valor. Então toda vez que eu envio esse formulário, o servidor vai checar se esse CSRF token acaba batendo com a seção do usuário. Então toda vez que eu estou ali com um formulário, que eu vou fazer alguma coisa, eu tenho o cookie da seção e a seção lá no servidor. Então todo o csrf pode ser qualquer sequência de caracteres, a gente chama de CSRF token, vai ser o novo token ligado aqui a essa seção.

**[02:09]** Ponto que o atacante, quando ele for tentar fazer esse envio aqui, ele não vai ter como gerar esse CSRF ligado com a seção do usuário, porque ele não está autenticado. Então, se ele tentar fazer um envio de formulário, ou enviar as informações, ele vai enviar apenas as informações convencionais do formulário. Então, o nosso servidor vai retornar um erro, falando, olha, você não enviou o CSRF. Mas, aí que está o problema, porque a nossa aplicação SPA está aqui.

**[03:12]** Daria para a gente poder tentar fazer alguma coisa usando o Nginx e etc. Eu já colocaria um CSRF aqui. Sim, daria para poder fazer algo do tipo. um CSRF aqui, sim, né? Daria para poder fazer algo do tipo. Mas isso aí é um cenário mais complicado. Às vezes o seu SPA nem faz parte ali da API REST. A API REST é de uma outra empresa. Então, o seu SPA já vem dessa forma aqui. Mas a gente não tem esse cenário. Então, a questão é que eu vou ter que carregar esse CSRF quando eu iniciar essa aplicação front-end aqui. Inclusive, deixa eu até fazer uma coisa para eu não quebrar esse projeto aqui.

**[04:07]** Eu acho que não estava rodando também o back. Deixa eu só ver se o meu login está funcionando, para a gente poder continuar. Está funcionando. Então, eu vou ter que carregar esse CSRF. Então, a API vai ter que me fornecer. E aí representa um risco. Eu tenho que tomar muito cuidado com a API liberando o endpoint que vai gerar esse CSRF. A ideia, a princípio, era que ficasse tudo do lado servidor. Mas agora tem uma aplicação que roda do lado front. Então, eu acabei fazendo algumas implementações aqui, eu quero me concentrar no conceito e mostrar tudo que foi implementado para a gente poder entender como funcionam as coisas.

**[04:58]** Então, aqui eu vou ter uma rota barra csrf, eu vou fazer um post, e aí eu tenho um código para poder fazer a geração desse token. Esse token pode ser qualquer coisa. A ideia desse token não é a gente gerar um algoritmo sofisticado, que gaste tempo. Ele tem que ter um certo tamanho, ele não pode ser muito pequeno, mas ele tem que ter um certo tamanho ele não pode ser muito pequeno mas ele tem que ser rápido esse CSRF não pode onerar a nossa aplicação então eu até estou usando uma lib para poder fazer a geração disso aqui mas eu poderia usar o próprio HMAC que a gente já sabe, é o HMAC com SHA256, porque eu vou ter uma chave secreta, a questão é ter uma chave secreta.

**[05:48]** Eu poderia fazer isso para poder gerar aqui um valor assinado, que é isso que a gente acaba fazendo para o token JWT, o valor assinado, porque quando eu receber ele de volta, eu tenho como fazer a verificação. Então, com essa lib aqui, nós instanciamos ela, geramos um secret qualquer, posso definir esse secret de algumas outras formas, mas aí com esse secret já definido ali no começo da minha aplicação, aqui nós vamos passar esse secret para poder gerar esse token, e esse token já vai ser posicionado no cookie da aplicação que nós vamos fazer essa proteção, mas também ele vai ser retornado no BORI. Tem muitas camadas, tem muitas coisas que a gente precisa entender aqui.

**[06:45]** Então, tem que ficar claro, eu poderia usar aqui um algoritmo meu, o HMEC Shadow 5.6, enfim. Como nós temos essa SPA, então, essa proteção do CSRF, ela é chamada de Signed Double Submit Cookie. Basicamente, nós vamos mandar duas vezes esse CSRF, nós vamos mandar de duas formas para poder garantir que não há uma requisição falsificada. Então a gente tem que sempre enviar essas duas vezes. Uma vai ser com cookie e outra num header http. Isso aí que vai fazer a nossa proteção.

**[07:35]** Para uma aplicação convencional eu faço um envio ali no formulário, ou posso fazer um envio no header também, que é uma outra forma, tá? Mas eu quero focar nessa aula aqui no back-end para que a gente entenda como que as coisas vão se dar. Então, tem aqui a biblioteca que eu instalei, né? Para poder facilitar a minha vida. Então, vamos colocar aqui no API login. Pode ser API login? Se bem que a gente está fazendo login aqui também, então depois dessas variáveis, vamos fazer aqui um post para http://localhost na porta 3000 barra csrftoken, não preciso fazer o envio nem nada, de mais nada aqui, vou fazer a minha chamada.

**[08:27]** Então, está aqui. Ele gerou aqui uma sequência que já tem um bom tamanho. E ele também está aqui com um cookie que vai ser gerado, que é o csrftoken. É o token, é o ant, a gente fala csrftoken, mas é o ant. É o token, é o anti, a gente fala CSRF token, mas é o anti. Então esse cookie tem uma diferença de um cookie de autenticação convencional que a gente deixa como HTTP only, não preciso ter essa preocupação com ele, mas ele vai ser secure e non, porque ele vai ser enviado lá pela nossa aplicação SPA, então eu preciso de ter um same site none, senão ele não vai ser enviado. Ele estando aqui no back-end me permite uma segunda forma para eu conseguir manipular, porque o que acontece em determinados browsers, cada browser tem a sua política para poder lidar com cookies mesmo que eu tenha um http only falso quando eu estou rodando com https se eu fizer um document cookie como esse cookie está sendo criado para o back-end e não lá para o front-end ele não deixa acessar, ele vai mostrar vazio da mesma forma então tem que tomar esse devido cuidado.

**[09:46]** Por isso que eu estou colocando isso aqui, porque a gente vai manipular ele de uma outra forma lá também. Então o ponto é o seguinte, voltando para cá, a primeira coisa que a SPA vai ter que fazer é guardar esse cookie lá, e esse outro valor ela vai precisar passar no header para que funcione. Na próxima aula eu quero falar sobre essa proteção. Eu vou testar ela do lado back-end para a gente poder ver ela funcionando na prática. Eu quero que você entenda muito bem porque essa implementação em SPA é muito crítica.

---

← [Simulando ataque CSRF](../m09-seguranca-e-boas-praticas/f428-m09-a07-simulando-ataque-csrf.md) · [Testando proteção anti CSRF Token diretamente na API](../m09-seguranca-e-boas-praticas/f428-m09-a09-testando-protecao-anti-csrf-token-diretamente-na.md) →
