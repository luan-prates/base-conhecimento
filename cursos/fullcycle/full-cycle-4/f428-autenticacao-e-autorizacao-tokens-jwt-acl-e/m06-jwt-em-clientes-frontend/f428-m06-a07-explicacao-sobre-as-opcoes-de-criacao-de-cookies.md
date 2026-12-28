---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "JWT em clientes frontend"
aula: 7
titulo: "Explicação sobre as opções de criação de cookies"
duracao: "11:11"
status: transcrita
conteudo_id: 15737
video_id: "2b6fcc3d-ad44-49c6-8e94-7920fe2e4550"
temas: []
---

# Explicação sobre as opções de criação de cookies

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [JWT em clientes frontend](f428-m06-jwt-em-clientes-frontend.md)

← [Vantagens e desvantagens ao usar localstorage](../m06-jwt-em-clientes-frontend/f428-m06-a06-vantagens-e-desvantagens-ao-usar-localstorage.md) · [Cookie http only - criação do cookie pelo backend](../m06-jwt-em-clientes-frontend/f428-m06-a08-cookie-http-only-criacao-do-cookie-pelo-backend.md) →

## Transcrição

**[00:00]** Nós já trabalhamos com cookie aqui no curso, nós já sabemos que a informação criada no browser e o próprio JavaScript que está no browser pode fazer a criação desse cookie, como a API que nós estamos nos comunicando pode retornar uma resposta com o header lá set cookie, que vai fazer com que o browser crie esse cookie. E cookie é uma esfera de muitos ataques, porque nós temos várias aplicações comunicando se o token está acessível, se não é, ele é passado automaticamente, não é que é o HTTP only ou não HTTP only. Então saber, pelo menos, o básico das configurações dos cookies é muito importante. Não só aqui para autenticação, mas porque você vai usar em algum momento, você vai ver o uso dele e aí você sabe exatamente as vulnerabilidades, o que pode e o que não pode ser feito.

**[00:55]** Então nós temos justamente esse cenário que eu posso tanto pedir para a minha API fazer a criação do cookie aqui no browser ou o próprio JS do browser fazer o cookie. Qual das formas que nós vamos trabalhar? Exatamente se a gente conhecer os fundamentos do cookie nós vamos entender como que funcionam as coisas. Eu acrescentei aqui na parte de docs da aplicação uma tabela que mostra cada opção existente e também para o sameSite que nós vamos ter algumas alternativas, o que é cada uma delas e a gente acabou usando na verdade aqui o strict para o sameSite. A parte do domain é justamente para qual domínio que esse cookie é criado.

**[01:46]** Ele é sempre ligado com o domínio. Então, se eu estou aqui no meu browser e eu peço para que seja criado um cookie aqui com JavaScript, etc. A ideia é que se eu estou trabalhando com esse JavaScript, vai ser criado com o domínio localhost. Ou se eu estiver em um outro domínio, vai ser o domínio xpto.com.com.br E também, o domínio vai acabar ajudando os browsers na política também de acesso. Apesar que a gente tem, nós já vimos aqui que o HTTP only faz com que a gente não tenha o acesso do document cookie, se eu tentar acessar vai retornar vazio, que eu tenho vazio agora porque eu não tenho nenhum cookie, mas quando eu coloco também o domínio, a informação que...

**[02:45]** Isso na verdade gerava muitas vulnerabilidades antes, mas os browsers hoje consideram aquelas opções ali também para ver se a gente consegue acessar o document cookie. Então não apenas o HTTP only faz com que a gente não acesse. Depende muito se esse cookie for seguro. Se esse cookie for seguro, aí o browser acaba implementando outras políticas, mas o domínio serve para isso. O path é qual é o caminho que aquele cookie é passado. Se eu tenho um cookie que a ideia é só para ser passada quando eu tentar fazer um refresh token. Então eu posso colocar um barra refresh token no meu cookie, por exemplo aqui, em path eu coloco aqui, vai ser barra refresh token.

**[03:35]** Então esse token vai ser passado apenas quando eu fizer a chamada para esse endereço desse domínio aqui no caso. Aí tem o Xpires, que é quando o cookie vai, a data de expiração dele, né? Eu posso usar o Xpires ou o MaxAge, que são duas abordagens diferentes. Tem o Secure, que restringe o cookie somente para conexões HTTPS. A gente tende a trabalhar sempre em desenvolvimento com não secure, porque você está usando sempre o HTTP, apesar que tem como trabalhar em HTTPS em desenvolvimento também. Esse secure acaba mudando muito em como o cookie é manuseado e tudo mais, ele muda, por exemplo, ele trabalha em conjunto aqui com o CMSite, dependendo de como você usar, o cookie nem é criado, o browser considera inválido.

**[04:29]** Aí vem o HTTP only, que é o que a gente vai usar para fazer esse envio automático, não preciso ficar acrescentando, mas não somente por conta dele, o cookie já tem essa ideia de ser enviado automaticamente. Não somente por conta dele, o cookie já tem essa ideia de ser enviado automaticamente. Nós vamos acabar tendo ataques. Eu posso ter ataque não de XSS, mas eu posso ter ataque de CSRF. Aí que vem também o same site para poder ajudar a mitigar isso. Mas quando eu estou trabalhando com o same site strict que nós já usamos lá naquele exemplo do nosso client back-end, que cria lá a sessão e vai criar o cookie da sessão no browser, nós estamos falando de um cookie que é criado ali para o mesmo domínio. Então o meu front-end que vai rodar no browser é a mesma aplicação que está rodando do lado do servidor. Então o domínio aqui acaba ficoco como strict.

**[05:46]** Então, se algum código tentar fazer esse envio usando o browser aqui para outro endereço, o cookie não vai ser enviado. Eu posso trabalhar com o lax, que é um meio termo entre o non e o strict. Os cookies são enviados somente para o mesmo domínio, mas eles podem ser enviados em um cross-site, ou seja, em um domínio diferente, quando eu tenho aquisições get. Então, vamos supor que você tenha aqui um lax com cookie xpto e aqui tem um link. Esse link vai para outro domínio qualquer, então nós podemos... ele vai aceitar o envio.

**[06:36]** E tem essa última opção aqui que é o non, que os cookies podem ser enviados a contextos diferentes, mas ele vai requerer que seja secure quando nós estamos trabalhando com ele claro que quando você tem o localhost ele não vai exigir que o secure esteja habilitado ali no cookie, então pensando aqui no caso da nossa API, vamos supor que a gente tenha aqui o domínio dela, que é o backend.com. E aqui é none. Então, apesar de eu estar rodando aqui no front-end, localhost 5.3, só para poder exemplificar, eu vou poder fazer o envio, quando eu fizer a chamada para esse backend.com, ele vai acabar enviando esse cookie.

**[07:39]** Se eu tivesse, por exemplo, um strict aqui, eu não conseguiria fazer esse envio. E ainda mais se for HTTP only, eu não teria controle nenhum. Está criado o cookie dessa forma, ele não vai ser enviado. O que a gente tem que se tocar é justamente que a gente acrescenta essa política do HTTP only justamente porque nós estamos querendo restringir o acesso aos tokens, porque os tokens para a nossa aplicação front-end e SPA estão servindo apenas para garantir que a gente continue autenticado, mas eu não preciso fazer nenhuma manipulação, a não ser quando eu tiver o primeiro login, eu posso extrair as informações do usuário, até mesmo guardar as informações básicas como nome e outras coisas no local storage.

**[08:32]** E aí os cookies ficam lá com os tokens, se eu precisar fazer um full refresh ali na aplicação, tem o usuário carregado no local storage, enfim. Então, por essas duas aplicações serem diferentes, e eu quero que esse cookie seja enviado automaticamente, eu vou ter que criar um cookie com o meu domínio da API aqui, com HTTP only. API aqui com HTTP only, então nesse caso vai ter que ser non e quando tiver um HTTPS aqui vai ter que estar marcado. Vai ser justamente essa configuração. E aí nesse ponto aqui nós temos, apesar dessa política que eu estou fazendo o envio automático, que teria marcado também, e o non, ele não tem restrição para poder fazer esse envio, eu não consigo, por exemplo, se eu fizer um fat para back-end.com, então os cookies dos tokens ou do token de acesso vai ser enviado.

**[09:45]** Agora, se a gente fizer um fat para xpto-atak.com, apesar de estar ali com o same site none, ele não vai ser enviado. Então eu tenho essa proteção e também como com HTTP only, eu não tenho nem acesso, mas quando... isso depende do browser, né? Esses browsers que dependem do Chrome, quando ele vê que eu tenho aqui um same site none com security, ele cria restrições políticas dele para poder não permitir esse acesso justamente por conta dessas vulnerabilidades. Mas a questão é, você depende da versão do browser, às vezes o usuário está acessando com o browser mais antigo, nós temos muitas variações do Chrome, então o HTTP only é de fato a diretiva que vai garantir que a gente não tenha esse acesso. Então, essa explicação aqui, ela é importante para a gente começar a nossa brincadeira.

**[10:49]** Na próxima aula, então, nós vamos, na API, começar a fazer a geração desse cookie para que ela tenha esse controle na hora de gerar. E aí, se eu tiver vários front-end se comunicando, eles vão precisar se preocupar, porque a política de segurança do cookie está sendo definida do lado server e ela não fica a cargo do próprio front-end.

---

← [Vantagens e desvantagens ao usar localstorage](../m06-jwt-em-clientes-frontend/f428-m06-a06-vantagens-e-desvantagens-ao-usar-localstorage.md) · [Cookie http only - criação do cookie pelo backend](../m06-jwt-em-clientes-frontend/f428-m06-a08-cookie-http-only-criacao-do-cookie-pelo-backend.md) →
