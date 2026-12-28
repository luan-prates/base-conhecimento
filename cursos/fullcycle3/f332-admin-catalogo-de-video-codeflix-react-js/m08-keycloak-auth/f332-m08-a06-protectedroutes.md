---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - React.js (Front-end)"
modulo: "Keycloak (Auth)"
aula: 6
titulo: "ProtectedRoutes"
duracao: "07:59"
status: transcrita
conteudo_id: 10691
video_id: "5f1deb61-bd14-40ef-9151-06da1514bbec"
temas: []
---

# ProtectedRoutes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - React.js (Front-end)](../f332-admin-catalogo-de-video-codeflix-react-js.md) › [Keycloak (Auth)](f332-m08-keycloak-auth.md)

← [refreshToken](../m08-keycloak-auth/f332-m08-a05-refreshtoken.md) · [Provider test & css keycloak](../m08-keycloak-auth/f332-m08-a07-provider-test-css-keycloak.md) →

## Transcrição

**[00:00]** Olá pessoal, como é que vocês estão? Espero que vocês estejam muito bem, eu estou muito bem, sejam muito bem-vindos, sejam muito bem-vindas a mais uma das nossas aulas. E agora a gente está com quase tudo pronto para lidar aqui com a nossa aplicação. Uma das coisas que eu queria trazer para vocês é que a gente vai adicionar mais um passo aqui, que é mais ou menos opcional. É muito importante que a gente faça, mas é importante que você entenda que a nossa aplicação agora usando o Key Cloak, ela já está mais ou menos pronta para trabalhar com todo tipo de autenticação. Só qual é a diferença? A gente ainda não criou um mecanismo dentro do React para dizer quais são as rotas protegidas e quais são as rotas públicas. Então o que é isso? Imagina só que a gente estivesse fora do Key Cloak, ou se a gente estivesse usando o Key Cloak de uma forma que não fosse um provider que eu tivesse algumas páginas que eu queria que o usuário acessasse, mesmo que ele não estivesse ali logado.

**[00:54]** Isso é importante para quando a gente utiliza não a configuração padrão do Key Cloak, que é aquela página de login, mas sim caso você queira criar uma página customizada. Então para você criar uma página customizada, deixa eu vir aqui dentro do nosso provider e mostrar para vocês uma coisa. A primeira coisa que a gente teria que fazer é modificar aqui o nosso login required para oss. Isso, check, acessou na verdade. E aí ao fazer isso, o Key Cloak vai checar a parte de autenticação, mas ele não vai forçar você a ir na página de login do Key Cloak. Ele vai esperar que você implemente uma, tá bom?

**[01:41]** E aí você poderia implementar uma página normal, React, e dentro dessa página você deveria utilizar aqui o nosso Key Cloak para fazer o login. Então você poderia montar um formulário, dentro desse formulário você setaria o request para enviar para o servidor a variável de controle de login, e aí ele lidaria com isso. Nesse curso a gente não vai ver isso, porque não é interessante para a gente aqui, então eu vou voltar, eu vou deixar aqui o nosso login required, mas é muito importante que você saiba. Não só isso, eu quero agora definir um mecanismo de proteção de rotas dentro da minha aplicação, para que quando o usuário não estiver mais autenticado, mesmo se eu não estivesse utilizando aqui a página do Key Cloak, ele conseguisse barrar. E aí para isso eu vou criar um novo componente aqui que eu vou chamar de Protected Route.

**[02:26]** Então a gente vai vir aqui em Protected Route. A primeira coisa que eu vou fazer, eu vou pegar meus imports, então a gente vai ter o React, o Uselect e o Navigate, React Router Done, perfeitinho. E aí a gente vai puxar aqui o nosso seletor que nós criamos nas aulas passadas, que ele vai ser o seletor responsável por dizer se o usuário está autenticado ou não. Então, com isso eu vou criar, vou dar um export aqui, numa constante que eu vou chamar de Protected Router. Ela vai ser um React componente que vai receber children. A gente pode passar mais de um parâmetro também, caso você queira. Aliás, para simplificar mais ainda a questão de chipagem, eu não vou nem permitir que você passe nenhum outro parâmetro.

**[03:13]** A gente vai ter aqui, basicamente, um componente que a primeira coisa que esse componente vai checar, vou deixar ele aqui por enquanto, ele vai checar se você está autenticado. Então, ele vai setar essa variável IsAuthenticated, puxando aqui do meu seletor, da minha Store, e aqui a gente vai fazer uma verificação. Se eu não estiver autenticado, eu vou dar um Navigate para um barra login. Então, aqui eu poderia ter um barra login ou alguma outra rota. No caso aqui, eu vou deixar barra login porque a gente vai criar uma rota dummy só para demonstrar isso. E aí, caso eu estiver logado, ele vai retornar children. O próximo passo, ele vai vir aqui no nosso app.tsx e agora a gente vai pegar todos esses elementos aqui e a gente vai compor eles com o nosso ProtectedRoute.

**[04:06]** Então, aqui, todos esses elementos que nós temos aqui até então. Deixa eu pegar aqui. Beleza, beleza. Prontinho. Então, todos esses elementos aqui, eu vou trazer o ProtectedRoute. E aí, logo em seguida, a gente vai vir aqui e vai fazer o import do ProtectedRoute. E aí, o único componente, no caso, que eu vou deixar do lado de fora, seria o componente de login. Então, para fazer ele aqui, eu já meio que criei uma página de login bem dummy mesmo. Então, essa página realmente não tem nada.

**[04:52]** Eu criei um novo componente aqui chamado login. Isso aqui é simplesmente para a gente demonstrar essa função. E aqui a gente vai ter a nossa rota de login. Então, eu vou criar aqui o nosso login. E aí, a gente vai simplesmente ter no barra login o nosso elemento login. Ela não vai ser uma rota protegida. Eu vou fazer, inclusive, melhor. Prontinho. Na verdade, a gente não precisa fazer mais nada. E aí, o que acontece é, caso a gente esteja autenticado, o nosso valor aqui vai continuar o mesmo.

**[05:38]** Mas, caso aconteça alguma coisa, eu vou forçar isso dentro da minha Store. Então, a gente vai vir aqui e vai setar um isAuthenticated. A gente está passando uma ação aqui. A gente pode checar essa ação. E eu posso vir aqui no meu, posso emitir, disparar uma ação dentro do meu Redux DevTools. E aí, quando eu estiver deslogado, por algum motivo, a gente vai receber essa mensagem. Lembrando que aqui é só um test dummy, para que a gente consiga ver o Redirect funcionando. Caso você queira implementar uma solução mais robusta, é claro, você vai ter uma página separada só para o login. Mas, toda a arquitetura, todo o mecanismo de Redirect vai ser o mesmo.

**[06:24]** Então, por isso é muito importante que a gente saiba desse mecanismo. Por último, para finalizar com chave de ouro, a gente vai fazer a parte do logout. A parte do logout é super simples. A gente vem aqui no nosso componente header. E a gente vai, primeiro, atualizar o teste, porque a gente vai modificar esse componente. Mas, uma das coisas que a gente vai fazer agora é, na função de onClick, você viu que eu coloquei um logout. Está vendo aqui, esse logout. Ele está, simplesmente, importando o meu keycloak do meu keycloak-config e chamando a função de logout. Já do keycloak. E aí, com isso, a gente já tem o nosso logout funcionando. Se eu vier aqui agora e clicar em logout, ele vai me redirecionar para a página de login do keycloak, onde eu posso vir aqui e colocar o meu usuário e senha.

**[07:14]** E ele vai me retornar para a URL anterior que eu estava tentando acessar. Beleza. E podem ver que ao navegar em todas as outras URLs agora, eu já estou logado. Então, eu não preciso mais ver aquela página. Então, a nossa aplicação de logout está funcionando como esperado. Tranquilo? E é isso, galera. Eu espero que você tenha curtido. Me fale o que você achou dessas aulas. O que está faltando para a gente é só a parte de teste, que vai vir logo em seguida, que a gente vai testar o nosso provider e os nossos componentes. Mas, todo o mecanismo de login e logout agora já está estruturado e a gente já pode começar com ele. Se ficou alguma dúvida, não deixe de mandar. Isso é bem importante. Me adicione em todas as redes sociais. É vitorml em todas elas. Eu vou ficando por aqui e vejo você no próximo. Até mais.

---

← [refreshToken](../m08-keycloak-auth/f332-m08-a05-refreshtoken.md) · [Provider test & css keycloak](../m08-keycloak-auth/f332-m08-a07-provider-test-css-keycloak.md) →
