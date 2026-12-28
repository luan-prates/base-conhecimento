---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Keycloak"
aula: 6
titulo: "Autenticação da api com keycloak"
duracao: "08:00"
status: transcrita
conteudo_id: 9585
video_id: "eb64bdbd-2963-4ee5-a1c1-ff2453df3158"
temas: []
---

# Autenticação da api com keycloak

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Keycloak](f338-m38-keycloak.md)

← [Definir guards de autenticação de api no laravel](../m38-keycloak/f338-m38-a05-definir-guards-de-autenticacao-de-api-no-laravel.md) · [Autorização do microsservico com keycloak](../m38-keycloak/f338-m38-a07-autorizacao-do-microsservico-com-keycloak.md) →

## Transcrição

**[00:00]** Como a gente não tem um front-end aqui rodando onde eu poderia fazer todo o processo de autenticação utilizando o Keycloak, o que a gente vai fazer? A gente vai fazer a autenticação através de token mesmo, ou seja, através de uma API. A API aqui do próprio Keycloak que ele oferece pra gente. Vamos ter o nosso token, então, de acesso daquele usuário e a gente vai validar, então, todo o nosso processo. Lembrando que eu vou utilizar este usuário que a gente já criou, este Carlos FC. Este usuário já está associado com este papel daqui, admin catálogo, e precisa ter esse papel pra conseguir ter acesso a esse nosso microserviço, e é isso. Basicamente, este vai ser o nosso fluxo. E eu vou utilizar, obviamente, este client daqui, que a gente criou no nosso admin catálogo de vídeo. Beleza. Então, é esse o nosso processo.

**[00:46]** Então, como que a gente faz essa autenticação aqui direto? Se você botar aqui em Helm, Helm Settings, temos aqui nossos endpoints que ele dá pra gente, e um dos endpoints é este daqui. Este é justamente este daqui, localhost 8080, que é onde está rodando o nosso microserviço. Está rodando o Keycloak. Alph Helms, o nome do nosso Helm, que é Full Cycle. Lembrando que o Keycloak trabalha com multi-tenas. Então, no caso, a gente está trabalhando com tenas com a empresa Full Cycle. Protocol OpenID Connect Alph. Então, eu vou copiar isto daqui. Vou copiar isto daqui. Vou abrir aqui o meu postman, pra mim fazer uma request. Postman.

**[01:31]** Antes de qualquer coisa, se eu só fazer aqui pra curiosidade mesmo. Vou tentar acessar aqui o meu microserviço. HTTP. Localhost 8000. Se eu acessar aquela rota que a gente criou. 8000. Parra API. Parra, se não me engano é MI. Vou colocar aqui nos cabeçalhos. Fazendo isso aqui. Preço Accept. E vou passar o Accept. ApplicationJson. Accept. ApplicationJson. E veja que está falando que eu não estou autenticado. Perfeito. Então, veja que eu só consigo acessar lá se eu estiver autenticado. É uma maravilha.

**[02:17]** Então, a gente já viu que eu tento acessar o endpoint. O nosso precisa de autenticação e não está autenticando. Nada demais, hein, então. Então, agora eu vou fazer uma request do tipo POST. Para aquele endpoint lá do que eu acabei de copiar. Vou mandar aqui só pra ele ir mostrando quais são os agents e colocando pouco a pouco. Vamos ver aqui quais são as informações que ele mandou pra gente. A foto aqui eu vou colocar aqui no nosso headers. Upset. Aqui eu passo de novo. E ele com Accept. ApplicationJson. Vamos ver. Invalid request. Assim, eu estou acessando o endpoint errado. Estou acessando o de ALPHA que é o que eu utilizaria no fonte-índice para fazer a autenticação. No caso, eu preciso do de Token.

**[03:02]** Vamos olhar aqui. Eu preciso desse daqui. Este de baixo. Copiei errado. Errei o que interrompe. Aconteceu aqui. Mando de novo. Olha só. Ele viu que agora aqui o nosso GrandType é inválido. Então, eu vou falar qual é o tipo de autenticação que eu vou utilizar. Então, no body dessa request, eu vou enviar aqui com um text. www.form.encoded. Então, eu vou enviar esse GrandType. Vou colocar que eu vou utilizar o password como critério de criptografia. Ou seja, critério de autenticação desse meu usuário. Password. Vou mandar. Vai colocar mais informações. Coloca que minhas credenciais estão inválidas. Beleza. Então, o que eu tenho que passar? Tenho que passar nosso client.id. Qual que é o nosso client.id?

**[03:49]** Bota aqui no nosso keycloak. Vamos aqui no nosso client. Qual client eu estou autenticando? Esse daqui. Vou copiar aqui o nosso client.id. Está aqui o client.id. Bota aqui e coloca o nosso client.id. Vamos ver o que vai acontecer. Está falando aqui que o nosso secret não foi enviado. Deu um no autorizado. Então, vamos passar aqui o nosso client.secret. Client.secret. Secret. E aqui nós vamos passar o nosso client.secret. Então, usando esse nosso cara daqui, já que eu estou autenticando por ele. Temos aqui as credentials dele. Lembra aqui o secret que eu te falei que a gente vai utilizar? Então, agora a gente copia ele aqui. Lembra que está marcado com essa opção. Coloca o client.secret. Agora, ele está falando aqui o nosso parâmetro username.

**[04:39]** Ou seja, por qual usuário eu vou autenticar? Não foi enviado. Então, vamos passar aqui o nosso username. Qual usuário eu vou autenticar? O Carlos. O Cycle. Ah, um ponto importante que eu acabei de esquecer. Eu vou vir aqui nesse usuário. Em credentials, eu não coloquei uma senha para ele. Deixa eu colocar uma senha. Colocar 1, 2, 3, 4, 5, 6. 1, 2, 3, 4, 5, 6. Não vou marcar essa senha como temporária. Se eu marco uma temporária quando ele autenticar, ou seja, ele acessar o Google Cloak aqui, ele fizer a autenticação. Ele vai pedir para eu colocar uma nova senha. Deixar ela como temporária. Vou deixar 1, 2, 3, 4, 5, 6. E deixar definitivo. Pronto. Isso é que é importante. Vamos mandar enviar agora. Está falando que nossos credenciais estão inválidos. Por quê? Porque faltou passar a senha que eu acabei de atualizar lá.

**[05:25]** Então, password. 1, 2, 3, 4, 5, 6. Então, veja. Eu estou autenticando com esse usuário. Lembrando que esse usuário já tem essa permissão. E, voilá. Deu certo. Veja que eu gera com a sextoken. Eu preciso desse token aqui. Então, eu vou copiar esse token. Só para mostrar o que tem de informação nele. Vou abrir o JWT. Vou marcar aqui o nosso algoritmo de criptografia. Que é o gas256. Coloca esse token aqui. Só para a gente ver. Veja que é um token válido. E aqui no payload dele. Veja que trouxe todas as informações que a gente precisa. Tem aqui o algoritmo utilizado. O tipo JWT. O CAD dele. E aqui.

**[06:11]** Aqui nós temos o Helm Access. Temos aqui os papéis. E aqui nós temos o nosso admin catálogo. Então, veja. Esse usuário tem essa permissão. Ou seja, ele tem esse papel. Então, logo, ele tem autorização para fazer isso. Então, quem cabe verificar isso é o nosso microserviço. Infelizmente, aquele package que a gente instalou. Ele ainda não tem esse... Ou seja, ele não tem esse recurso para validar. Esse Helm Access. Ele valida através desse Resource Access. Que não faz tanto sentido, na minha opinião. Porque ele está validando os acessos de... Que o usuário tem acesso dentro do próprio Click Cloak. Enfim, mas a gente consegue de forma manual. Mesmo com a abstração que o pacote tem ali. A gente consegue sim. Validar isso. Mas basicamente é isso que a gente tem. Então, só para verificar aqui.

**[06:57]** Volta aqui nesse nosso endpoint. Vou passar agora aqui na authorization. Podia passar aqui o próprio reader. Chamar aqui o reader. Passar aí o nosso authorization. Reader. E o token. Isso aqui já vai funcionar. Veja que já retornou um True. Retornou um. Acesso 200. Se eu não passo. Já falha. Porque eu não estou autenticado. E eu também posso passar por aqui. Fica mais fácil. Autorization. Passo o nosso token do tipo reader token. Passo aqui o nosso token. E... Voila! Então veja que a gente está conseguindo agora acessar. De forma autenticada. Agora o que a gente tem que fazer? Eu já garanti que eu consigo só acessar com um token. Um token válido. Mas... Agora eu tenho que garantir também. Que quem está acessando tem autorização.

**[07:43]** Para realmente acessar o nosso microserviço. Então qualquer pessoa autenticou em qualquer lugar. Um cliente que não tem autorização. Para fazer a gestão de vídeos. Ele conseguiria fazer a gestão de vídeos. Porque a gente não fez o papel de autorização ainda. E certamente a gente vai fazer a partir das próximas aulas.

---

← [Definir guards de autenticação de api no laravel](../m38-keycloak/f338-m38-a05-definir-guards-de-autenticacao-de-api-no-laravel.md) · [Autorização do microsservico com keycloak](../m38-keycloak/f338-m38-a07-autorizacao-do-microsservico-com-keycloak.md) →
