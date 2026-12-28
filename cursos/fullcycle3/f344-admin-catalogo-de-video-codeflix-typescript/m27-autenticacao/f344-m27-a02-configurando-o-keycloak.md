---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Autenticação"
aula: 2
titulo: "Configurando o Keycloak"
duracao: "13:29"
status: transcrita
conteudo_id: 12206
video_id: "c8b4f03e-a4ca-482f-a4eb-4a1efa40f2ff"
temas: []
---

# Configurando o Keycloak

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Autenticação](f344-m27-autenticacao.md)

← [O que veremos na autenticação](../m27-autenticacao/f344-m27-a01-o-que-veremos-na-autenticacao.md) · [Entendendo como vamos usar o token JWT no Nest](../m27-autenticacao/f344-m27-a03-entendendo-como-vamos-usar-o-token-jwt-no-nest.md) →

## Transcrição

**[00:00]** Salve, Dez, beleza? Continuando nossa saga aqui no nosso CodeFix, nosso admin do catálogo. Claro, para a gente poder trabalhar com o KeyCloak, nós precisamos de rodar o KeyCloak e a gente vai fazer isso com o Docker também. Então, bora aqui para o VSCode, que o nosso objetivo é deixar esse KeyCloak levantado, rodando aí juntamente aqui com a nossa aplicação. Como eu expliquei para vocês que a gente não vai precisar ficar rodando o KeyCloak para poder trabalhar, vocês vão entendendo isso no decorrer das aulas, mas já é um aviso. Eu vou criar um Docker Compose separado para permitir que a gente rode o KeyCloak somente quando a gente quiser. Apesar que eu posso ter vários serviços dentro de um Docker Compose e rodar somente os que eu quiser, mas como aí tem a questão do DevContainer, aí toda vez vai ter que ficar fazendo o up, passando somente os serviços que a gente quer, é bom criar, eu posso ter quantos Docker Composes a gente quiser.

**[00:59]** E mesmo criando esse Docker Compose separado, que está aqui dentro do mesmo projeto, se a gente quisesse fazer alguma comunicação do Nest direto com o KeyCloak dentro da rede do Docker, eles vão estar na mesma rede, mesmo que estejam em Docker Composes separados, mas é porque eles estão ali na mesma pasta e o Docker Compose verifica isso. Então, eu vou fazer o seguinte aqui. Eu vou pegar aqui o docker-compose.keycloak.yaml e vou jogar essa configuração aqui. Eu estou pegando uma versão mais nova do KeyCloak, que essa parte aqui da... essa QIIO, não sei se pronuncia assim, é um Container Registry lá da Red Hat, que mantém aí o KeyCloak.

**[01:52]** Então, cuidado quando você vier um JBoss, eu não sei se eles atualizaram, isso ficaria lá no Docker Hub, se eu não me engano, acho que é alguma coisa JBoss KeyCloak, eles não estavam atualizando para as últimas versões, que eles mudaram a parte administrativa, antes era AngularJS, colocaram React, tem várias mudanças legais. Então, pegue aqui sempre desse repositório a partir de agora. Eu vou rodar o comando dev, porque aí ele vai habilitar ali um servidor, levantando aí com o H2, que é o banco de dados, que é como se fosse um SQLite, mas é feito em Java, e que não importa qual é o tipo de banco de dados, não vai ter influência nenhuma aqui para o nosso desenvolvimento, quanto mais simples a gente rodar, vai ser melhor.

**[02:38]** Então, vai rodar ali na porta 8080, com o usuário admin, admin. Como eu estou aqui dentro do DevContainer, eu não vou conseguir rodar isso, deixa eu abrir aqui um novo... Acho que esse aqui eu estou rodando o ReactMq. Estou rodando ele de forma separada. Vou deixar bem claro o que eu vou fazer aqui, docker-compose-f, docker-compose-keycloak. Por que ele não está me dando auto-completar? Eu não sei. Keycloak, yaml up. Pronto. Então, deixa ele fazendo a configuração e coisas de quarkus e tudo mais.

**[03:23]** Na hora que ele mostrar que ele está disponível, aqui ele está rodando o servidor em modo de desenvolvimento, como a gente não colocou no banco de dados, ele não tem que ficar rodando as migrações dele, fazendo nada, é bem simples. Então, vamos pegar aqui localhost na porta 8080. Vamos ver se a gente consegue rodar isso. Logar aqui na parte administrativa. Está aí. Toda a interface agora bonitinha. O usuário administrativo. E está tudo certo. Uma coisa que eu quero fazer, isso aqui não é devidamente obrigatório, o Realm Master, ele pode continuar existindo, você pode continuar ele para gerenciar os outros realms, mas só de prática aqui, vamos criar um novo realm e deixar isso já pronto.

**[04:24]** Vou colocar Cold Flicks, que seria aí o nosso projeto. Então, tem um realm aqui que não é o master e eu já quero deixar um usuário pronto aqui para a gente poder brincar com ele. Então, vou colocar aqui um admin arroba user.com, username, que é o mais importante, estou colocando como e-mail, mas tem o e-mail também. Já vou colocar aqui o e-mail verificado, a gente pode colocar essas políticas que o usuário tem que redefinir senhas e coisas do tipo. First name, last name não é importante. Vou colocar admin, admin. Então, fez aqui a criação e eu já vou colocar aqui em credentials, fazer um reset password, vou colocar secret.

**[05:20]** Acho que está bom, um bom password, não é? Para, não é temporário. Então, deixa eu salvar aqui o password, tem o meu password aí com o algoritmo de criptografia. E aí a gente pode já fazer aqui um teste. Eu já quero gerar um token nessa aula. Deixa eu pegar aqui uma requisição que eu tenha. Já tenho isso aqui pronto. Vou deixar aqui fácil no API.http que vocês podem pegar. Então, eu faço um localhost na porta 8080, passando o meu realm, que é codeflix.

**[06:07]** Aí aqui eu quero gerar um novo token. Lembrando que a requisição para poder gerar esse novo token, a gente não passa um json, o que Cloak utiliza o form URL encoded. Então, vou passar aqui o usuário que vai ser user, arrobauser.com, a senha vai ser secret. Aí o grant type que eu estou usando aqui é o próprio password e o client ID eu não tenho. Então, nós vamos... criar aqui um client ID. E aí que é a questão, que eu não precisaria... A nossa aplicação não precisaria ter um client ID para poder fazer a verificação do token. A gente só está gerando um aqui para poder fazer a geração do token, porque quem vai gerar o token, de onde ele vai vir?

**[06:58]** Vai ser lá do front-end. Nós temos a aplicação React, a gente vai ter um client ID, de onde ele vai vir? Vai ser lá do front-end. Nós temos a aplicação React, que vai ter um módulo aí no curso. O usuário vai lá, se autentica, vai ter um client lá ligado ao front-end e tudo mais. Então, a gente teria aqui um CodeFlixAdminFront-end. Vou deixar dessa forma aqui. Deixar bem claro o que a gente está fazendo. Então, clico aqui em Next, não preciso fazer mais nada. Beleza. Então, eu tenho esse cara aqui, que eu vou jogar para cá. Então, eu consigo fazer a minha chamada. E o que ele deu de zika aqui?

**[07:46]** Não estou rodando na porta 8080? Ou será que o meu servidor não caiu? Colocar o host na porta 8080. Eu estou rodando aqui na porta 8080. Deixa eu só atualizar isso aqui. Está ok. Ou o meu REST client bugou, fiz alguma coisa de errado aqui. O problema é CodeFlix tudo juntinho. E não devolveram uma resposta, que é estranho. Colocar o REST client, e não devolveram uma resposta, que é estranho. Coloquei três hashtags. Se for meu URL em code, está correto. Vamos tentar usar um postman aqui para ver o que está acontecendo.

**[08:40]** Então, deixa eu pegar um endereço que é mais fácil. Deixa eu dar dois zooms aí para vocês conseguirem ver o que eu estou fazendo. Então, aqui eu jogo o post. E o que eu estou fazendo? Então, aqui eu jogo o post. Não quero enviar nada, só quero ver se ele vai... Está. No princípio aqui está ok. Deveria pelo menos ter uma resposta de erro aqui. Eu acredito que tenha alguma coisa errada, então vou fazer o seguinte. Deixa eu fazer um rebuild.

**[09:31]** Eu vou reiniciar tudo. Alguma coisa era para ele dar um erro, não está acessível, alguma coisa assim. Só joguei o endereço lá e deu certo. Pronto. Então, deixa eu instalar a extensão do REST client, que aí vai ficar tudo com o syntax highlight aqui. E tem alguma coisa... Estranho. Se eu fizer somente a requisição... Sem passar os dados. Tem algum bug aqui. Eu verifiquei algumas coisas aqui no VS Code. Tem algo bem curioso que quando ele está fazendo o local host, parece que ele está fazendo de dentro do próprio container.

**[10:21]** Então, ele não conseguiria sair para ver ali a porta 8080. No caso, eu estou falando aqui do dev container. Então, o que eu vou fazer para continuar utilizando o dev container? Pode ser um bug da biblioteca, isso pode ser mudado depois. Você verifique no momento que você está vendo essa aula. Eu acabei habilitando aquela estratégia que a gente fala muito nos eventos e também durante as aulas para poder comunicar containers que estão em rede diferente. Eu acabei habilitando a estratégia do host docker internal. Então, a gente habilita ali um extra host dentro do container e coloca essa linhazinha aqui.

**[11:07]** Host docker interna equivale a host gateway. Ele vai mudar o setup host do container. Então, a gente vai ter aqui o 172.17.01, que é o gateway do docker, que é a saída para onde os containers, se eles querem bater na minha máquina, acessar a internet. Vai ser esse IP, ele pode ser diferente entre os computadores. Normalmente é esse IP, por isso que é bom colocar esse host gateway que o docker vai pegar o IP do momento e jogar lá. É mais seguro do que fixar esse IP aqui. E aí, você faz a edição do seu setup host para que ele bata no 127.0.0.1. Então, para quem está aí no Mac ou no Linux mesmo nativo, você vai fazer um vim etc.hosts, aí você vai colocar 127.0.0.1 host docker interno.

**[12:07]** E quando a gente fizer essa chamada aqui que vai sair do container, vai bater na minha máquina e vai redirecionar para o próprio localhost. Para quem está no Windows, você tem que editar o arquivo, se é dois pontos, barra Windows, system32, barra drivers, etc.hosts, precisa ser editado num programa que você tenha permissão administrativa, que está lá dentro da system32. Aí você adiciona essa mesma linha, 127.0.0.1 host docker interno. Mas se você não estiver usando o dive container aí também, mantenha aqui localhost.

**[12:54]** Estou mostrando aqui os desafios que a gente às vezes acaba tendo por atualizações das próprias ferramentas que a gente está utilizando durante a aula. Então, ao fazer aqui a chamada, eu tenho aqui o meu access token. E ele retorna ali o refresh token também, que é o objetivo da aula, ter o QCloak funcionando e conseguir gerar um token que eu já consigo brincar, fazer algumas coisas aqui com o Nest, pessoal. Então, QCloak instalado, tudo configurado, vamos avançando aqui para a gente colocar essa quantificação em prática. É isso aí e até a próxima.

---

← [O que veremos na autenticação](../m27-autenticacao/f344-m27-a01-o-que-veremos-na-autenticacao.md) · [Entendendo como vamos usar o token JWT no Nest](../m27-autenticacao/f344-m27-a03-entendendo-como-vamos-usar-o-token-jwt-no-nest.md) →
