---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - React.js (Front-end)"
modulo: "Keycloak (Auth)"
aula: 4
titulo: "KeycloakProvider"
duracao: "10:06"
status: transcrita
conteudo_id: 10689
video_id: "fd14cde1-fd4c-4dff-9ded-5874b90fd9e9"
temas: []
---

# KeycloakProvider

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - React.js (Front-end)](../f332-admin-catalogo-de-video-codeflix-react-js.md) › [Keycloak (Auth)](f332-m08-keycloak-auth.md)

← [authSlice](../m08-keycloak-auth/f332-m08-a03-authslice.md) · [refreshToken](../m08-keycloak-auth/f332-m08-a05-refreshtoken.md) →

## Transcrição

**[00:00]** Fala pessoal, como é que vocês estão? Espero que vocês estejam muito bem. Eu estou muito bem. Sejam muito bem-vindos, sejam muito bem-vindas a mais uma das nossas aulas. Aqui agora, nessa aula, galera, a gente vai fazer a parte do nosso Provider. O Provider vai ser o arquivo que ele vai estar gerenciando e controlando toda a parte de login dentro da nossa aplicação. Ele é um dos arquivos mais importantes porque dentro dele que a gente vai guardar as informações de que o usuário está autenticado ou não e fazer essa ponte com o Key Cloak. Como você viu, a gente criou a configuração do Key Cloak e a gente criou o nosso Outlines dentro do Redux Store. O Provider e a Converter2 vão se conectar, como a gente vai agora sincronizar as informações que estão no nosso servidor com a nossa aplicação, permitindo que o usuário logue, deslogue e seja autenticado de forma correta, beleza?

**[00:45]** Então vem aqui comigo que a gente vai criar isso agora juntos, tá bom? A primeira coisa que a gente vai fazer aqui é vir aqui dentro da nossa aplicação e criar uma pasta de Providers e dentro dessa pasta de Providers eu criei um arquivo chamado Key Cloak Provider. Então, agora, a primeira coisa que eu faço é dar um import aqui no React, claro. Não só isso, eu acho que eu vou precisar do UserEffects. Ele importou coisa demais. Vou pegar aqui o UserEffects e vou fazer os meus importes básicos. Logo em seguida a gente vai vir aqui e vai dar um useDispatch. Vai importar o useDispatch do React Redux e depois a gente vai vir aqui agora e utilizar o nosso amigo Key Cloak Config.

**[01:34]** Esse arquivo que a gente criou, lembrando aqui o nosso Key Cloak Config. Então esse vai ser o nosso importe. Logo em seguida a gente vai começar a puxar todas as ações que nós criamos anteriormente na aula anterior aqui. Olha só, o setIsAuthenticated, setLoginLoading, setToken, setUserDetails. Todas essas actions. Então a gente vai fazer isso agora, tá? Eu já tenho esse importe colocado aqui, olha só. Deixa eu fazer uma correção, inclusive, aqui a gente setSlogan, pronto. E aí, o que que acontece? Vamos criar agora o nosso Provider. Então a primeira coisa eu vou dar aqui o const KeyCloakProvider. Ele vai ser um componente funcional do React.

**[02:22]** E a gente vai receber Children, tá? E aí eu vou tipar aqui, inclusive, a gente vai ter aqui dentro da nossa tipagem, né? A gente vai receber Children aqui, então eu posso fazer dessa forma, eu posso vir aqui e tipar o objeto Children. Posso dizer que Children vai ser vai ser um ReactNode. E aí eu vou dar logo um export nele aqui embaixo, porque a gente vai exportar esse Provider. Ou eu poderia simplesmente utilizar essa tipagem do ReactFC, fazer dessa forma, criar um type aqui.

**[03:08]** As duas formas estão de acordo, as duas formas são simples. Por enquanto a gente vai prosseguir com essa daqui, tá bom? E aí, no nosso Provider aqui, tá? Vou voltar aqui e dar o export nele. O que eu vou fazer? A primeira coisa que a gente vai fazer é pegar o nosso Dispatch, então a gente vai setar aqui o const Dispatch. Vai ser igual o useDispatch, ou seja, a gente criou uma instância do nosso Dispatch aqui, que está sendo tipado da nossa Store. E aí, logo em seguida, eu vou ter a nossa configuração inicial, tá? Então, eu vou ter aqui o nosso const KeyCloakProvider.

**[03:57]** InitKeyCloak, perfeito. Ele vai ser uma função assíncrona, porque a gente vai estar fazendo requests para o servidor. Então, é muito importante que a gente trabalhe dessa forma. Então, olha só o que eu vou fazer. A primeira coisa que a gente tem que fazer aqui é jogar esse código para dentro do try catch. Então, a gente vai ter um try e a gente vai ter um catch. Dentro do nosso try, a primeira coisa que eu vou fazer é verificar se o usuário está autenticado no servidor do KeyCloak. Então, a gente vai ter aqui um const isAuthenticated. Vai ser igual ao nosso KeyCloak init. Então, a gente vai dar aqui o nosso instancial, o nosso servidor do KeyCloak. E aqui ele recebe duas opções muito importantes de saber.

**[04:45]** Então, aqui a gente tem um onload. E o nosso onload recebe, vamos dizer assim, alguns parâmetros, algumas strings que já são definidas. No nosso caso, a gente tem o login required, que basicamente diz que quando eu iniciar, se eu não estiver autenticado, eu vou deixar que o meu login seja mandatório. Ele é requerido, então é necessário que a gente faça o login. Então, se eu estiver autenticado, se autenticated, olha só. Então, a gente vai ter aqui, ó, já até completou aqui pra mim. Basicamente, a gente vai setar na nossa store que o usuário está autenticado. A gente vai atualizar o token com KeyCloak.token.

**[05:31]** E a gente vai setar os detalhes do usuário aqui. Esse user details, na verdade, a gente pode fazer um pouco melhor. A gente pode pegar todas as informações do usuário. Então, eu vou colocar até esse aqui. Aqui a gente vai criar uma variável chamada userInfo. E esse userInfo, a gente pode fazer a utilização aqui dessa função do KeyCloak, que vai puxar as informações desse usuário que está logado na nossa aplicação. E aí sim, a gente passa ela pra dentro da nossa store. Caso eu não esteja autenticado, então eu tenho um else aqui dentro desse else, a gente vai ter que forçar aqui a nossa store a entender que esse usuário não está identificado.

**[06:17]** Caso eu tenha algum erro, a gente pode fazer o login do erro e setar aqui também o nosso isLoading pra falso, porque aí, de fato, a gente não vai utilizar nada. Beleza? Não só isso. Agora a gente vai ter que chamar essa função assíncrona aqui dentro de algum lugar. Então, o que vai acabar acontecendo é que todo esse código que a gente criou tem que estar rodando dentro de um userEffect. Então, a gente vai ter um userEffect aqui. E dentro desse userEffect, a gente vai jogar essa nossa função que a gente acabou de criar. Essa nossa função assíncrona aqui.

**[07:04]** Beleza. Agora eu tenho que atualizar aqui as minhas dependências, porque toda vez que eu disparar uma novação, eu quero que esse userEffect seja requisitado novamente. E o que está faltando aqui pra gente é definir o que acontece quando o meu token vai expirar. A gente vai ver isso daqui a pouquinho. Mas, por enquanto, eu vou simplesmente adicionar uma função adicional aqui. Vou colocar, por enquanto, NULL. Não vai fazer nada. Bom. Então, por enquanto, a gente já deixou pronto para a próxima aula, mas daí a gente já tem uma ideia.

**[07:52]** Com isso, olha só, o que falta pra gente fazer é simplesmente ter o nosso retorno aqui. Eu preciso retornar token. E aí, a gente acabou de criar o provider. Logo em seguida, a gente vai vir aqui dentro do nosso índex. Eu já fiz isso, mas, no nosso caso, a gente teria que importar. E agora, eu quero que você preste bastante atenção, porque eu caí nesse erro. Infelizmente, a versão atual do Keycloak, não conecta bem com a última versão do React. Ou seja, se você estiver rodando a aplicação no modo strict, que é o modo que a gente está rodando, se você está utilizando essa mesma codebase, esse é exatamente o modo que a gente está trabalhando.

**[08:39]** É muito importante que você coloque o provider do Keycloak fora do React.strictMode. E o que é isso? Era muito comum pra gente vir aqui e colocar o provider do Keycloak aqui em app, e não funcionaria. Você vai ficar com um loop infinito. Então, depois de muito procurar no GitHub, e ver algumas pessoas reclamando, eu descobri que existe esse hack, onde a gente pode colocar fora aqui do nosso React.strictMode, a gente coloca o provider da história, depois vem o Keycloak, e aí a gente salva os dois. Com isso, a gente já tem uma aplicação rodando. E o que isso quer dizer? Quer dizer que se a gente vier agora pra dentro da nossa aplicação, se eu vier aqui localhost 3001, quando eu iniciar a minha aplicação, você pode ver que já tem um state aqui na barra, muito rápido, ele já está meio que configurado pra lidar com a nossa autenticação.

**[09:42]** Ainda falta a gente configurar a partir do token, mas isso aí a gente vê na próxima aula. Então é isso, galera. Eu espero que você tenha curtido essa aula, me fale o que você está achando. Se ficou alguma dúvida, me fala também. Uma das suas dúvidas, elas são muito importantes pra mim e pra você. E até onde todas as redes sociais, vitor.mlmk, em todas elas, tá bom? Eu vou ficando por aqui. Eu vejo você na próxima. Até mais.

---

← [authSlice](../m08-keycloak-auth/f332-m08-a03-authslice.md) · [refreshToken](../m08-keycloak-auth/f332-m08-a05-refreshtoken.md) →
