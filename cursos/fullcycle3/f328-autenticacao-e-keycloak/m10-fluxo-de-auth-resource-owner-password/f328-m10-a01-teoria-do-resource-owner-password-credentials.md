---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Fluxo de auth - Resource Owner Password Credentials"
aula: 1
titulo: "Teoria do Resource Owner Password Credentials"
duracao: "07:48"
status: transcrita
conteudo_id: 11027
video_id: "a1c51648-ba5f-421b-b159-d967fe87f736"
temas: []
---

# Teoria do Resource Owner Password Credentials

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Fluxo de auth - Resource Owner Password Credentials](f328-m10-fluxo-de-auth-resource-owner-password.md)

← [Implementação do logout](../m09-fluxo-de-auth-hybrid-flow/f328-m09-a04-implementacao-do-logout.md) · [Implementação do login](../m10-fluxo-de-auth-resource-owner-password/f328-m10-a02-implementacao-do-login.md) →

## Transcrição

**[00:00]** Salve, Devs. Beleza? Continuamos a saga aqui no Kikloke. Agora, nós vamos ver o próximo fluxo de autenticação, que é justamente esse nome grandão aqui. Na verdade, ele tem dois nomes envolvidos. Um deles é o Resource Warner Password Credentials ou Direct Grant, que é bem menorzinho, até mais fácil para fazer a referência. Tudo é a mesma coisa. Às vezes, você pode encontrar mais Direct Grant, porque o nome fica até mais interessante de falar. É um Grant Direto. Como vai funcionar esse fluxo de autenticação? Eu vou até pegar o diagrama de sequência.

**[00:49]** Temos esse cenário aqui. O usuário vai acessar a aplicação Cliente. Nós não vamos redirecionar o usuário para o Kikloke. Essa própria aplicação vai ter lá o seu formulário de login com o nome e com a senha. Ao digitar, vai ser enviado uma requisição HTTP para o servidor de identidade. Ele pega e retorna o access token, retorna o ID token, retorna os tokens para a nossa aplicação Cliente. Se estiver no caso de uma aplicação express, é armazenado na sessão. Se estiver no caso de um React da vida, armazena-se ali nos cookies. Pronto, estou com esses tokens aí, posso utilizar esses tokens no meu ecossistema.

**[01:41]** Então, é um fluxo de autenticação que nós manipulamos as credenciais. Isso pode representar alguns riscos de segurança justamente por essa nossa manipulação. Então, esse fluxo é recomendado para quais situações? Se eu tenho um ambiente confiável, que eu vou rodar essas minhas aplicações, inclusive o Kikloke, e também eu tenho um ambiente ali, uma necessidade que a autenticação tem que ser mais simples. Então, eu não precisaria fazer aqueles fluxos lá, fazer várias requisições, porque isso aqui é bem rápido. Eu só envio as credenciais e devolve o token. Pode ser que às vezes também você tenha uma necessidade de ter um fluxo de autenticação mais complexo por conta de alguma necessidade da sua empresa.

**[02:34]** A gente vai trabalhar com o envio da senha, mas após isso tem que fazer tais coisas. Então, você tem essa flexibilidade para poder usar esse fluxo e ter uma liberdade para poder definir outras coisas após essa autenticação. Retornou o token ali, você pode fazer outras coisas. Mas a gente precisa ficar ligado com algumas desvantagens em relação a esse fluxo. Se você precisar utilizar a autenticação de dois fatores, já não vai suportar. Você terá que usar o Kikloke, o Kikloke suporta isso por padrão, está embutido lá. Login por redes sociais também vai ficar complicado de fazer essa implementação.

**[03:24]** O Kikloke também permite isso. Lá naquela tela de login do Kikloke, a gente pode ativar o login por Google, Twitter, Facebook, Instagram, etc., qualquer coisa que você necessitar. Então, é aquela história. Você tem mais controle sobre a questão da autenticação, mas você vai acabar perdendo alguns recursos. Às vezes, pode valer a pena, se você não utiliza a rede social, não está utilizando o two-factor e etc. Um outro detalhe também em relação ao single sign-on, que é aquela questão de eu me autenticar uma vez, se eu acessar outras aplicações, já estou autenticado. Se você estiver fazendo essa... autenticação por uma aplicação back-end, por exemplo, eu tenho ali o Express, então, eu tenho o formulário HTML, que envia para o Express, o Express envia para o Kikloke, então, eu não tenho single sign-on.

**[04:26]** Nesse caso, se eu bater no Kikloke por um outro client, eu não estou autenticado, aquele client não está autenticado. Se você fizer isso com o React, funcionaria, mas, mesmo assim, representa um problema de segurança, justamente porque a senha está sendo enviada pela própria aplicação. Você pega aplicações como o Facebook, como o Google, você não vai conseguir fazer um resource warner para poder trabalhar com a autenticação deles. Eles vão sempre exigir que você use um authorization code, você imagina só essas plataformas permitindo que você acesse a senha do usuário.

**[05:19]** Seria um risco tremendo de segurança. Mas, quando você faz essa autenticação ali pelo React, a gente acaba tendo um cookie de autenticação, mas o problema dessa questão do single sign-on é porque você não fica batendo, eventualmente, lá no Kikloke para poder fazer a renovação. Então, acaba que esse single sign-on se torna uma fantasia, porque num authorization code, eventualmente você continua a voltar lá no Kikloke, ele vai gerar um novo token novamente, você força para ele ir lá e essa autenticação é renovada. Uma vez que você está usando esse resource warner aqui, você está com um token, se o access token estiver expirado, simplesmente você faz o refresh token.

**[06:13]** Nesse caso, o refresh token não está garantindo essa questão ali do cookie de autenticação para você poder ficar sempre autenticado. Não, você só está renovando o token para poder usar na comunicação em outros lugares. Então, a gente precisa ficar ligado nas vantagens e desvantagens que a gente tem, mas o grande ponto aqui é que você tem uma autenticação a ser feita e ela tem que ser bem simples, e agregar aqueles outros fluxos ali é você querer perder um pouco mais de performance e complicar. Poxa, você faz uma requisição, já troca pelo token, armazena ali e já está ótimo. Às vezes você não precisa desse single sign-on, é uma aplicação bem específica, enfim.

**[06:59]** Então, por isso que é importante conhecer esses fluxos para, de fato, você saber qual seria adequado. Eu estou com a aplicação mobile, estou com a aplicação web, aplicação de command line, etc. Qual desses fluxos que a gente poderia utilizar? Talvez possa ser mais de um, às vezes um é adequado. Ou saber as vantagens. Se eu usar esse fluxo aqui nesse contexto, eu vou ter menos disponibilidade de usar os recursos ali do próprio keycloak, enfim. Então, show de bola, isso aqui vai ser bem fácil da gente fazer a implementação. Eu vou fazer a implementação pelo próprio Express, porque ela é bem simples. Lá no React, seria a mesma coisa, só a gente enviar as iniciales no final das contas. Então, vamos seguindo aqui a nossa mini saga, que eu sei que é bem fácil.

**[07:47]** É isso aí e até a próxima.

---

← [Implementação do logout](../m09-fluxo-de-auth-hybrid-flow/f328-m09-a04-implementacao-do-logout.md) · [Implementação do login](../m10-fluxo-de-auth-resource-owner-password/f328-m10-a02-implementacao-do-login.md) →
