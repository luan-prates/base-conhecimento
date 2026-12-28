---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Autenticação com KeyCloak"
aula: 5
titulo: "Configurando o keycloak no microservico"
duracao: "15:56"
status: transcrita
conteudo_id: 10408
video_id: "79f912e9-f234-4a09-b347-192b53d8697c"
temas: []
---

# Configurando o keycloak no microservico

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Autenticação com KeyCloak](f330-m32-autenticacao-com-keycloak.md)

← [Adicionando as dependências do spring security](../m32-autenticacao-com-keycloak/f330-m32-a04-adicionando-as-dependencias-do-spring-security.md) · [Configurando o keycloak jwt converter](../m32-autenticacao-com-keycloak/f330-m32-a06-configurando-o-keycloak-jwt-converter.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer o hands-on. Vamos codificar a parte da segurança na nossa aplicação. Então, bora lá. Vamos aqui, vamos fechar. A gente já importou as dependências. A gente vai abrir aqui o SERVICE dentro de Infrastructure. SERVICE-MAIN-JAVA-CONFIGURATION. E aqui, como vocês já devem imaginar, a gente vai ALT-INSERT-JAVA-CLASS-SECURITY-CONFIG. Então, a gente vai fazer as configurações aqui da parte de segurança. Vamos colocar as anotações aqui. CONFIGURATION-ARROBA-ENABLE-WEB-SECURITY e ARROBA-ENABLE-METHOD-SECURITY. O METHOD-SECURITY é para que a gente possa fazer verificação nos nossos controllers. E não só aqui nessa classe, como eu vou mostrar pra vocês. A gente vai lá no nosso controller poder colocar ARROBA-SECURITY-HAS-ROLE, ARROBA-ROLE e assim por diante. Então, a gente precisa habilitar através desse cara. E aqui, SECURITY-ENABLE-TRUE-JSR, que é pra usar a especificação. A gente pode habilitar TRUE também. E o PREPOST-ENABLE, ele já é habilitado por padrão, então é meio redundante a gente habilitar aqui. Então, não precisa. Beleza, agora sim. Vamos começar a configurar aqui então. Então, o que a

**[01:45]** gente vai fazer? A gente vai expor pro mundo um BIN do tipo SECURITY-FILTER-CHAIN. O SPRING-SECURITY, galera, pra eu explicar rapidamente aqui pra vocês. O SPRING-SECURITY, ele nada mais é que um punhado de filtros de requisição que interceptam a nossa requisição, que é o papel do filtro, antes de chegar na camada do DISPATCHER, que é a camada onde vai buscar qual método, de qual controller que ele vai chegar. Então, entre a requisição que chega no servidor e o método que vai lidar com essa requisição, a gente tem uma dezena de filtros e interceptors no meio. E o SPRING-SECURITY é um filtro desse que tem dentro dele vários filtros. Então, por isso que o BIN do SPRING-SECURITY é um SECURITY-FILTER-CHAIN. Legal, então ele é o SECURITY-FILTER-CHAIN e ele recebe aqui a HTTP SECURITY, HTTP FINAL, e ele retorna um BIN. E a gente vai dar um RETURN HTTP.BUILD. E aqui a gente ALT ENTER, ADD TO SIGNATURE. Beleza. O que a gente vai fazer aqui então? Vamos começar a configurar a nossa SECURITY-CHAIN, a gente vai começar a configurar a nossa corrente de segurança, o nosso filtro de segurança aqui. Então vamos

**[03:30]** lá, o primeiro deles é o CSRF, ele recebe uma lambda csrf.disable, a gente vai desabilitar o CSRF. O que a gente acha do CSRF? É CROSS-SITE-REQUEST-FORGERY, ou seja, é uma forma que o SPRING dá pra gente por padrão, que ele configuraria um filtro, que ele vai pegar todos os métodos POST e ver se tem um parâmetro, que é o parâmetro do CSRF, que eu esqueci agora qual que é o nome, mas eu acho que é, eu não vou lembrar qual que é o nome, mas é um parâmetro que vem no POST com um ID randômico que foi pré-gerado e devolvido pelo próprio SPRING. Mas aí você pode estar pensando, mas se é uma camada de segurança a mais que o SPRING tem, por que a gente está desabilitando ela? A gente justamente está desabilitando ela porque ela é uma camada STATEFUL, como eu falei, ela é uma camada pré-gerada, só que normalmente quando a gente está trabalhando com os serviços, o front-end é um cara totalmente apartado. Então, por ser um cara totalmente apartado, a gente não vai trabalhar com ele aqui agora, não vamos conseguir guardar o CSRF, então por isso a gente vai desabilitar.

**[05:09]** Beleza, próximo passo, AUTHORIZE HTTP REQUEST, e a gente vai colocar uma lambda aqui também. Fazendo um disclaimer rápido, se você conhece o SPRING Security, você deve estar falando, nossa, mas por que você está fazendo dessa forma? Na minha humilde opinião, essa forma fica mais legível, porque eu vou começar a configurar aqui dentro, fica mais legível do que fazer tudo uma linguição só, que ele também permite. Essa forma, na verdade assim, no final da aula, quando tiver tudo configurado, eu vou mostrar para vocês, e vocês vão lembrar desse exato momento que eu estou falando, que vai ser mais legível assim, versus o linguição. Mas aí depois eu mostro para vocês a linguição completa, como é que fica, e vocês vão concordar comigo. Mas vamos mudar a procedência aqui.

**[06:00]** Então, AUTHORIZE, e a gente vai começar a configurar aqui a parte das rotas, e toda a sua autenticação. Então vamos lá, AUTHORIZE, ENTER MATCHERS, barra, QUEST MEMBERS, e aí põe um asterisco para ser uma regex. Então seria QUEST MEMBERS e tudo para frente, .resnroll, e a gente vai colocar aqui, admin, ou vai ser QUESTMEMBERS.

**[06:49]** Ah, e na verdade, faltou a parte do catálogo, então catálogo, admin, ou catálogo QUESTMEMBERS. Beleza, qualquer uma dessas duas roles. A gente colocou lá em minúsculo, mas a gente depois vai converter para maiúsculo, porque ele fica um pouco mais semântico, normalmente as roles são todas em maiúsculo. Beleza, então vamos para a próxima. Então a gente configurou basicamente, para este padrão de URL, sempre que vier a QUESTMEMBERS, a gente espera que ele tenha ou a role admin, ou a role de QUESTMEMBER. Eu vou apertar CTRL D para duplicar essa linha, e aí vamos começar a configurar os outros. Então, CATEGORIES, catálogo admin, ou catálogo CATEGORIES.

**[07:47]** Vamos duplicar, GENERALS, catálogo admin, ou catálogo GENERALS. Vamos duplicar de novo, VIDEOS, catálogo admin, ou catálogo VIDEOS. E aí por último, a gente não vai duplicar, a gente vai usar ANY REQUEST HAS ROLE, e aí catálogo admin. Ou seja, se não se encaixar em nenhum desses padrões de REQUEST, for uma outra rota, ele vai precisar ter ADMIN, ou seja, é um DENY ALL ao invés de PERMIT ALL por padrão.

**[08:38]** E aí é claro, se nas boas práticas, a gente pode CTRL ALT C, e a gente vai extrair para uma constante chamada ROLE, ADMIN e REPLACE ALL. Aí vamos fazer para esses caras também, CTRL ALT C, ROLE, CAST MEMBERS, CTRL ALT C, ROLE CATEGORIES, CTRL ALT C, ROLE GENERALS, CTRL ALT C. ROLE VIDEOS.

**[09:25]** Foi de bola. Bacaníssimo. E aqui a gente vai deixar PRIVATE mesmo, porque é só aqui que nos importa. Dando a procedência, a gente vai configurar agora a parte do OAuth Resource Server. Então, OAuth.jwt. E aí a gente vai colocar aqui, JWT Authentication Converter, que vai ser o nosso conversor. Vamos lá, a gente vai criar esse nosso conversor. O que significa? Significa que o JWT é um token, perfeito?

**[10:11]** Normalmente a gente usa ele quando a gente quer fazer a autenticação stateless. E para isso a gente precisa também saber converter esse token, essa string, esse token, em uma entidade do próprio Spring Security. Então é a parte da conversão. E para isso a gente vai usar um converter customizado, porque o próprio Kikloke tem o padrão dele de token, então não tem como a gente usar o converter padrão. Mas, na verdade, pensando melhor aqui, para essa aula não ficar tão extensa, eu vou deixar para configurar isso aqui na próxima aula. E vou terminar aqui com esse cara, beleza? Então vou deixar aqui, todo, next, class.

**[11:00]** Porque senão vai ficar muito extenso aqui essa aula, a gente já está com 11 minutos, então na próxima a gente foca só nisso. E tem bastante código nesse cara também, quer dizer, bastante em aspas, mas tem coisas que a gente tem que prestar atenção. Próximo passo, Session Management. Então a parte de gestão de sessão, Session Management.disable. A gente não vai ter sessão. Quer dizer, disable não, a gente vai configurar Session Creation Policy para Session Stateless. Então a gente não vai ter sessão de fato, mas a gente vai configurar dessa maneira, falando para ele que ele é stateless. E por último, headers. A configuração de headers, headers.frameoptions.sameorigin.

**[11:50]** Então a gente tem que garantir que o cookie que a gente setar depois que o cara fizer uma autenticação, que no caso a gente talvez nem use isso aqui, mas é importante porque justamente a gente desabilitou o CSRF. Então garantindo que o cookie que vem é sempre sameorigin, o mesmo host que foi criado para ele ser usado, a gente já meio que quebra um pouco isso aqui. Porque o forgery é quando outra pessoa no site dela faz um post roubando o cookie de autorização de uma pessoa e simulando uma request em nome dela. Só que como aqui a gente vai falar que o cookie precisa vir sempre do sameorigin, então não vai se aplicar, ele não vai conseguir roubar o cookie que a gente tem para ele ler.

**[12:42]** Show de bola. Então por hora é isso, na próxima aula a gente vai fazer essa configuração. Agora retomando, lembra que eu falei do Linguição e por que eu prefiro deixar assim, que para mim fica muito mais claro? Olha como seria se não fosse dessa forma. Vou fazer aqui, vou copiar ele e vou mostrar para vocês aqui em cima. Seria basicamente aqui, o ponto seria isso, ponto disable, seria isso aqui tudo, aqui, e aí seria ponto end, o office server, ponto justwt, end, session management, ele não está, deixa eu ver aqui o porquê.

**[13:46]** Ah tá, é porque o office server tem que vir por último aqui nesse caso. Então vamos trazer esses caras para cima, para cá, e um end aqui, session management, o header também, ele é um cara final. Então deixa eu trazer esses caras para o comecinho. Está vendo, o próprio builder já se atrapalha todo. Trazer os caras para cá, aí isso aqui estaria aqui, end, isso aqui tudo estaria aqui, e aí end de novo.

**[14:42]** E aí o build não vai poder estar aqui, então vai ter que ser assim, e o build vai ser assim depois. E aí a gente identa aqui o código, e beleza, é isso. Bom, eu não sei vocês, mas eu acho que é muita chamada de método direto. Esse é o modo salsichão que eu comentei. Eu particularmente não gosto, acho que fica muito confuso. Nessa abordagem aqui, eu acho que fica bem mais separadinho. Bom, eu sei que aqui é a parte de configuração do request, aqui é a parte do research server, aqui session management, aqui headers, aqui CSRF.

**[15:35]** Então na minha visão esse fica muito mais separadinho, dá para ver melhor o que a gente está configurando. Aqui eu acho que fica um limbo, mas se você quiser você pode fazer aí da forma como você achar melhor. Combinado? É isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Adicionando as dependências do spring security](../m32-autenticacao-com-keycloak/f330-m32-a04-adicionando-as-dependencias-do-spring-security.md) · [Configurando o keycloak jwt converter](../m32-autenticacao-com-keycloak/f330-m32-a06-configurando-o-keycloak-jwt-converter.md) →
