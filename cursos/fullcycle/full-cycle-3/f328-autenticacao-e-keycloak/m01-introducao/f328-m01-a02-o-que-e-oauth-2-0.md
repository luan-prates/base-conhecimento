---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Introdução"
aula: 2
titulo: "O que é OAuth 2.0"
duracao: "11:09"
status: transcrita
conteudo_id: 10859
video_id: "3a7fe680-8c2b-4e6f-905a-996ec2009bfc"
temas: []
---

# O que é OAuth 2.0

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Introdução](f328-m01-introducao.md)

← [Introdução e overview do módulo](../m01-introducao/f328-m01-a01-introducao-e-overview-do-modulo.md) · [O que é Open ID Connect](../m01-introducao/f328-m01-a03-o-que-e-open-id-connect.md) →

## Transcrição

**[00:00]** Salve, DAS, beleza? Continuamos essa saga aqui no QCloak. Vamos para a primeira aula aqui do curso. Não adianta nada a gente estudar o QCloak ou ver o tal do OpenEDConnect sem que a gente saiba o que é esse OAuth2. O OAuth2 é a base de tudo o que a gente vai fazer daqui para frente no curso. Então, se você não conhecer esse cara, você não vai entender de onde estão vindo as coisas. Eu acredito que todo mundo que esteja vendo aqui essa aula, mesmo que você não conheça o OAuth2, alguma vez na sua vida você passou por isso ou utilizou de forma implícita. Eu vou te dar um exemplo. Quando você criou uma conta aí no Facebook, no Google, no Twitter, no GitHub, e que você precisou acessar a API deles, você está trabalhando com o OAuth2, se você não sabia.

**[00:57]** Para que você receba a autorização dessas plataformas, sejam elas quais forem, para acessar a API delas, tem o OAuth2. O OAuth2 hoje é o principal. Ele é chamado de framework, não framework com esse conceito que a gente está acostumado a trabalhar com linguagem de programação, mas framework como um conjunto de recursos e ferramentas que vão permitir que alguém autorize um terceiro a acessar os seus recursos ou acessar os seus recursos em nome de um usuário. É isso que o OAuth2 prevê. Apesar de a gente estar trabalhando...

**[01:43]** Vamos supor, eu crio uma conta lá no Facebook para poder acessar a API deles e conseguir buscar coisas dos usuários, como foto e o perfil. Apesar de a gente ter uma autenticação nesse contexto, porque para autorizar, eu preciso estar autenticado, isso é uma premissa muito básica, eu não consigo autorizar sem que alguém esteja com a identidade estabelecida. Se eu estiver em um show, autenticar significa mostrar o ingresso e me autorizarem a entrar ali dos portões para dentro. Agora, aquele ingresso meu é VIP, ele é básico, então eu estou autorizado a ir para a área VIP ou para a área básica. Então, a autorização prevê isso.

**[02:30]** Apesar de a gente ter que trabalhar com a autenticação, ele foca apenas em autorização. Na verdade, esse cara já existe há muito tempo. Esse material todo que eu estou mostrando aqui para vocês, eu vou disponibilizando no código fontes, que já vai estar no curso. Ele já tem, fazendo as contas, eu estou gravando aqui em 2023, ele já tem 24 anos. Na verdade, ele partiu de uma iniciativa de grandes empresas, então Microsoft, Ahu, Facebook, todo mundo se uniu ali. E na Internet Engineering Task Force, vou puxar ele para cá de volta, aí a nossa famosa IATF, que determina os padrões, uma das entidades que determina os padrões da Web, foi criado esse padrão.

**[03:24]** Mas, na verdade, a gente já teve 1.0, que era um padrão mais focado em autenticação, não tinha esse escopo específico do O2. Mas esse padrão que faz todo o sentido, e ele é muito utilizado, porque é um padrão open source e que, de fato, atende e resolve os problemas desse cenário, que é um terceiro querendo acessar os serviços de alguma plataforma ou de alguma coisa na Web. O O2 é focado inteiramente na Web. Vamos pensar que lá no começo da Web, a gente não tinha essas necessidades, não tinha um sistema sendo criado ainda como a Web é hoje. Então, não tinha essa necessidade de um site acessar o outro, de um sistema Web acessar o outro.

**[04:14]** Mas, ali, depois dos anos 2000, a Web foi crescendo e cada vez mais coisas sendo migradas para a Web. Então, a necessidade é cada vez maior das plataformas se comunicarem. E era um problema justamente porque não se tinham paradigmas, não se tinha um padrão. Então, o O2 estabeleceu esse padrão. Claro que ele só veio a vingar aqui em 2012, mas hoje é o principal padrão para que você se comunique com uma plataforma de terceiros e tenha ali todo o fluxo, toda a questão organizada de como essas plataformas de terceiros vão consumir as informações de outras aplicações. Mas, para a gente poder entender como funciona o O2, nós temos que entender quatro agentes que participam dessa comunicação.

**[05:04]** E esses quatro agentes vão participar da autenticação do Kiklok porque o Kiklok utiliza o O2 no final das contas também. Então, a gente precisa conhecer esses caras. Eu tenho o Resource Warner, o Auth Server, o Client e o Resource Server. Então, vamos imaginar o Resource Warner como se fosse... Eu estou querendo... Vou pegar o cenário aqui. Esse que, inclusive, está escrito. Eu tenho uma aplicação que eu construí que quer acessar ali algumas coisas do Google Drive para poder, sei lá, ler, escrever alguma coisa lá. E essa aplicação minha vai ser acessada por esse usuário. Então, eu, como aplicação, tenho que ter permissão lá do Google Drive para poder acessar os recursos em nome desse usuário.

**[05:54]** Então, nesse caso, o usuário é o nosso Resource Warner. Ele é o dono ali dos dados. Ele é o motivo de a gente estar fazendo essa comunicação. Mas o Resource Warner também pode ser um aplicativo, se ele for o proprietário dos dados, o proprietário do recurso. Às vezes, eu não tenho um usuário diretamente. Eu tenho uma aplicação e uma outra aplicação vai se comportar ali como usuário. Ela quer utilizar essa outra que vai consumir os recursos lá da plataforma que a gente quer acessar. O Auth Server vai ser o servidor de autorização. Então, lá na Google, nós vamos ter um servidor de identidade, como se fosse o Kikloke. E esse cara vai autorizar as aplicações de terceiros a consumirem os recursos.

**[06:44]** Então, a gente tem toda a questão dos escopos, o que pode ser consumido ou não. Então, o Auth Server estabelece o que essas aplicações podem acessar ou não. Temos o cliente, que é o próprio aplicativo que a gente está construindo, que quer acessar lá o Google Drive. Então, é o serviço que quer consumir o outro, que quer ter a autorização para poder acessar o outro. E o Resource Server, que é justamente o próprio Google Drive. O que eu quero acessar, no final das contas? Eu quero acessar o Google Drive, eu quero acessar as APIs do Google, como o Google Maps ou outras coisas do tipo. Então, são esses quatro caras. Se a gente fosse estabelecer um diagrama de sequência, acho que fica até mais claro agora para poder visualizar tudo isso aqui.

**[07:30]** Primeiro, eu tenho um Resource Warner, que pode ser um usuário ou pode ser uma outra aplicação. Então, ele vai manifestar o desejo de fazer o login. Então, ele se comunica primeiro com quem? Ele vai se comunicar com o Auth Server, com a Authorization Server. Aí, ele vai mandar aqui... Que, tá, você que está querendo fazer o login, beleza. Mas aqui, nesse caso, a gente já manifestou que eu quero acessar os recursos por intermédio da aplicação cliente. Então, ele vai mostrar ali uma tela de consenso. Olha, você está tentando acessar por intermédio dessa aplicação, essa aplicação está querendo pegar o seu usuário, está querendo pegar suas informações pessoais, etc.

**[08:20]** Você aceita isso, tem um termo de serviço, um termo de contrato, para que você aceite, porque a partir dali, a aplicação vai consumir essas informações e você aceitou esse contrato. Beleza, quando isso aqui acontece, então, você já tinha tentado acessar essa aplicação cliente aqui, que ela acaba redirecionando para cá, que não está aqui nesse fluxo, mas aí, ele vai enviar um código de autorização, a gente chama de authorization code, para o cliente. Então, o cliente vai mandar uma requisição de volta para o off-server, falando assim, olha, tá, você me deu aqui o código de autorização, me entrega aí o token de acesso, que, no final das contas, tende a ser sempre um JWT, mas pode ser qualquer tipo de token.

**[09:19]** Então, quando o off-server volta esse token aqui para a aplicação cliente, então, é um token de acesso em nome do usuário. Então, essa aplicação aqui, ela pode acessar lá o resource server, que é o Google Drive, que é a API do Google Maps, e consumir os recursos, modificar informações, etc. Então, vai ocorrendo aqui essa troca nesse meio. Então, o off-server justamente estabelece todo esse contrato aqui, que eu tenho uma aplicação que vai acessar, que vai manipular informações em nome do resource runner, que pode ser um usuário ou que pode ser uma aplicação cliente. Esse aqui que a gente viu, esse fluxo aqui, é apenas um fluxo do Alt-1.

**[10:09]** É por o Kiklow que incorpora o Alt-1, então, ele incorpora também os outros fluxos de autenticação. Esse fluxo aqui é normalmente utilizado por aplicações web. Ele pode ser até utilizado por aplicações que estão expostas na web. É o fluxo que a gente chama de authorization code flow. Então, basicamente isso. A gente vai entendendo mais no decorrer do processo, principalmente na prática. Na hora de ver esse processo acontecer, lembre-se desses quatro pilares aqui, desses quatro agentes. E aí você vai mastigando melhor como isso vai acontecendo no final das contas. Mas eu acredito que esse diagrama de sequência aqui tenha ficado bem claro.

**[10:55]** É bem simples. Eu manifesto o desejo de login e aí o off-server se comunica com o meu cliente e depois eu consigo acessar o meu resource server. Show de bola, pessoal. Então, vamos continuar na nossa saga. É isso aí e até a próxima.

---

← [Introdução e overview do módulo](../m01-introducao/f328-m01-a01-introducao-e-overview-do-modulo.md) · [O que é Open ID Connect](../m01-introducao/f328-m01-a03-o-que-e-open-id-connect.md) →
