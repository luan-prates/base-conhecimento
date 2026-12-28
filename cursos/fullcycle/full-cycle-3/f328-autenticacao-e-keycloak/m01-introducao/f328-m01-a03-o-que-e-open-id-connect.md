---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Introdução"
aula: 3
titulo: "O que é Open ID Connect"
duracao: "10:43"
status: transcrita
conteudo_id: 10860
video_id: "71de3beb-aea5-405a-90c6-4697577a6bfb"
temas: []
---

# O que é Open ID Connect

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Introdução](f328-m01-introducao.md)

← [O que é OAuth 2.0](../m01-introducao/f328-m01-a02-o-que-e-oauth-2-0.md) · [O que é o Keycloak](../m01-introducao/f328-m01-a04-o-que-e-o-keycloak.md) →

## Transcrição

**[00:00]** Salve, devs. Beleza? Continuamos essa saga aqui no Kikloke. Vamos falar agora do Open Ended Connect, que é o principal protocolo de autenticação que nós vamos utilizar ali no Kikloke. Ele é o que vai garantir que a gente consiga autenticar qualquer tipo de aplicação que a gente queira. É o principal meio que a gente tem ali, não é o único. Não dá para falar que o mundo inteiro só usa Open Ended Connect, porque não é assim. Nós temos necessidades, mas necessidades específicas. Mas na última aula, a gente falou ali sobre o Autune. Então, vamos guardar tudo o que a gente aprendeu aqui sobre que ele é um padrão de autorização, que apesar de ter um login envolvido, ou melhor, de ter autenticação envolvida, é para autorizar, ou seja, como é que eu vou pegar um aplicativo de terceiro e autorizar que ele consuma recursos de uma outra aplicação por intermédio de um usuário ou de ainda uma outra aplicação.

**[01:06]** Então, como a gente falou na última aula, que desde quando a web começou a expandir, então, as empresas foram criando seus sistemas, os sistemas precisavam se comunicar e, claro, que necessitavam de autorização e de autenticação. Então, no começo dos anos 2000, começou várias experimentações, vários padrões surgindo. E nenhum paradigma, nenhuma forma que fosse compatível com aplicações mais antigas, com as aplicações atuais, que funcionassem com várias linguagens de programação, que funcionassem com os principais protocolos. Então, houve uma iniciativa da comunidade de tecnologia, essa iniciativa chamada de OpenID, para poder criar um protocolo de autenticação que o mercado pudesse usar, que fosse bem amigável, que fosse compatível.

**[02:02]** E essa iniciativa da comunidade acabou virando uma fundação chamada de OpenID Foundation. Essa fundação é 100 frinds lucrativos e tem pessoas das grandes empresas, de várias empresas renomadas no mercado, Google, Amazon, Microsoft, etc., fazem parte da OpenID Foundation. Essa fundação acabou criando, em 2006, a versão 1 do OpenID, que permitia que os usuários se autenticassem em diversos sites sem que eles precisassem se repetir na autenticação.

**[02:47]** Vamos supor que eu cheguei ali no Google Drive, mas eu já me autentiquei, se eu acessar o Gmail, eu não preciso me autenticar de novo. Então, com o OpenID versão 1, a gente já conseguia fazer essa situação, eu me autenticava no lugar e não precisava me autenticar para poder acessar aplicações que utilizassem esse servidor de identidade, esse servidor de autenticação. Isso aqui é chamado de single sign-on. Me autentico uma vez, não preciso me autenticar de novo. Porém, esse 1.0 aqui não vingou. Eu tinha vários problemas de vulnerabilidade, etc., porque para um padrão ser muito bom na web, ele não pode só tratar de autenticação, e a OpenID tratava mais estritamente de autenticação.

**[03:38]** Então, acabou que, no final das contas, as coisas não deram certo para que, em 2014, a OpenID Foundation, ela já estava desenvolvendo isso há um tempo, mas aí ela lançou a versão 2, que é a OpenID 2.0, que foi chamada de OpenID Connect. Então, esse 2.0 foi abandonado, mas a gente pode estabelecer como 2.0. E aí o jogo mudou totalmente o cenário, porque, ao invés de eles reinventarem a roda, pensaram assim, poxa, o Alt-Tools é um padrão estabelecido no mercado. Basicamente, as empresas da web utilizam esse padrão para poder trabalhar com autorização. Não é um padrão que especifica a autenticação. Então, por que não a gente criar um padrão em cima do próprio Alt-Tool que acrescentasse a autenticação?

**[04:29]** Então, o OpenID Connect é exatamente isso. A gente poderia colocar aqui até um igual, que é OpenID, ou melhor, o Alt-2.0 mais a autenticação. Exatamente isso. A gente pode até falar assim que o OpenID Connect é o Alt-Tool mais uma camada fina envolvendo ele, que é a própria autenticação. Então, como vai funcionar as coisas? A gente vai ter os mesmos fluxos de autorização do Alt-2.0, mas, no meio desse fluxo, a gente vai agregar ali um token JWT, que vai ser o token da autenticação.

**[05:20]** A gente chama ele de ID token. Nós vamos continuar tendo o token de acesso, que é aquele token que a aplicação cliente vai mandar lá para quem ele quer consumir para que ele possa consumir os recursos. Aqui nós temos o fluxo, como funciona o OpenID Connect, utilizando aquele fluxo da aula anterior, que é aquele authorization code, que é um dos fluxos do Alt-2.0. Então, lembrando que vai ser idêntico ao fluxo do Alt-2.0, porém acrescentando a gerência da autenticação no meio. Então, imagina eu, como o resource warner, que eu sou usuário, eu vou acessar lá o meu cliente que quer consumir os recursos do resource server.

**[06:06]** Lembra do que a gente falou lá na aula do Alt-2.0? Então, eu acessei o meu cliente, não estou autenticado. Então, o meu cliente não gerencia essa autenticação, ele redireciona lá, porque a gente chama de provedor de identidade ou identity provider. Pode ser o QCloak ou pode ser lá o off-server do próprio Google. Mas esse provedor de identidade, esse provedor de identidade aqui, ele é o off-server no final das contas. Então, quando ele veio para cá, ele vai redirecionar para o browser do usuário. Olha, tem que fazer o login. Então, o usuário insere as credenciais, envia lá para o provedor de identidade, aí ele vai devolver aqui a autenticação do usuário.

**[06:59]** Agora, quando ele devolve essa autenticação de usuário aqui, ele está devolvendo para uma URL de retorno da aplicação cliente. Então, vamos supor que já está configurado assim aqui. Quando acontecer o login para essa aplicação cliente, vai devolver para cliente.com, arroba... Ou melhor, arroba, estou pensando em usuário. Cliente.com, aí ele coloca esse code, depois a gente vai ver o formato dele, como o KubeCloak utiliza. Ele vai ser um hash, um grandão e tal. Aí, o que a aplicação cliente vai fazer? Ela recebeu aqui esse código, ela vai enviar esse código de autorização para que o provedor de identidade devolva os dois tokens.

**[07:51]** Vai devolver o ID token, que é o token que representa a nossa autenticação, e é um token JWT, aí o que é legal, porque eu posso inspecionar, é bem fácil de a gente verificar as informações. Qualquer tipo de projeto, em qualquer linguagem de programação, consegue lidar com esse token muito facilmente. E aí, ele retorna também o access token. Lembra lá do access token? Que o off-server retornava para que a gente pudesse acessar os recursos do resource server em nome do usuário? Pois é. Então, eu recebo esses dois carinhas. Então, eu já estou autenticado em posse desse carinha aqui, e eu posso enviar uma requisição lá para o Google Drive, para quem que eu vou acessar, passando esse access token, porque esse cara aqui vai ter condições de ver que esse access token é válido, que ele foi gerado, de fato, por esse provedor de identidade.

**[08:51]** Então, esse é o fluxo. Não é muito difícil de entender, uma vez que a gente viu ali o OAuth 2.0 e agora o Open Ended Connect, no final das contas, é isso. Vai mudar de acordo com o fluxo do OAuth 2.0. Se eu estiver em uma aplicação back-end, esse cliente aqui é um back-end, aqui a gente está tratando que ele é um web, aí esse fluxo se torna bem mais simples. Eu já posso pegar, eu posso fazer de duas formas. Eu posso já tentar diretamente, eu tenho uma credencial, eu acesso o provedor de identidade, ele já me devolve os tokens, ou eu posso já pegar aqui as credenciais do usuário, já envio para cá, ele já devolve o token. Eu não tenho esse authorization code retornado para poder depois fazer a troca pelos dois tokens.

**[09:41]** Enfim, tudo é entender qual o tipo de aplicação que você tem e qual o fluxo que vai ser adequado para a gente poder fazer a nossa autenticação. Então, esse aqui é o Open Ended Connect. Isso aqui permite que eu consiga trabalhar com qualquer linguagem de programação. O Open Ended Connect não tem restrições. Posso trabalhar com o Java, C++, PHP, etc., com qualquer framework, você consegue integrar. Claro que você vai encontrar ali, às vezes, já uma biblioteca, vai facilitar a sua vida, é até melhor você usá-la, porque ela vai até fazer algumas verificações a mais de segurança, evitar alguns tipos de ataque, mas a gente consegue fazer esse processo aqui facilmente tendo apenas o HTTP, você não precisa de mais nada, porque o Out2 é um padrão que funciona em qualquer lugar, então, o Open Ended Connect também vai funcionar da mesma forma.

**[10:38]** Pessoal, show de bola. Então, vamos continuar a nossa saga. É isso aí e até a próxima.

---

← [O que é OAuth 2.0](../m01-introducao/f328-m01-a02-o-que-e-oauth-2-0.md) · [O que é o Keycloak](../m01-introducao/f328-m01-a04-o-que-e-o-keycloak.md) →
