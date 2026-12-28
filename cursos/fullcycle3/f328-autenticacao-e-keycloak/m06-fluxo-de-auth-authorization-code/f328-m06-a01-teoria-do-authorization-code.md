---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Fluxo de auth - Authorization Code"
aula: 1
titulo: "Teoria do Authorization Code"
duracao: "09:41"
status: transcrita
conteudo_id: 10938
video_id: "52c4c66c-0ce3-41fa-a7d1-e196d214ab2f"
temas: []
---

# Teoria do Authorization Code

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Fluxo de auth - Authorization Code](f328-m06-fluxo-de-auth-authorization-code.md)

← [Criando base do projeto Node para montar os fluxos](../m05-fluxos-de-autenticacao/f328-m05-a02-criando-base-do-projeto-node-para-montar-os-fluxos.md) · [Criando redirecionamento para o Keycloak](../m06-fluxo-de-auth-authorization-code/f328-m06-a02-criando-redirecionamento-para-o-keycloak.md) →

## Transcrição

**[00:00]** Salve, Devs. Beleza? Continuar essa saga aqui no Key Cloak. Agora, nós vamos começar com o primeiro fluxo de autenticação e um dos fluxos mais utilizados, se não for o mais utilizado, para poder trabalhar tanto ali com o Auth2, mas também quando nós temos o Open Edge Connect, usando aí o próprio Key Cloak, que é o Authorization Code. Ele é um fluxo de autenticação e de autorização também, porque tem ali o Auth2, mas espero que você entenda quando a gente está falando de fluxo de autenticação, tem autorização ali envolvida também, mas ele é um fluxo que é muito utilizado em aplicações web.

**[00:48]** Ele pode ser tanto utilizado em aplicações como essa aqui, que é a aplicação Node, que roda do lado do servidor, mas também em aplicações SPA, que são aplicações diretamente que estão rodando ali no browser, como também a gente pode usar em mobile. Ele é muito legal, porque ele dá um nível mais alto de autenticação, porque a gente acaba redirecionando o usuário para ele poder fazer o login lá dentro do próprio ambiente do Key Cloak. Então, acaba que aquele formulario de login do Key Cloak é mostrado para ele e se redireciona de volta para a nossa aplicação e termina-se o processo. Então, eu quero mostrar aqui no decorrer das aulas como que seria o fluxo disso a partir de um diagrama de sequência.

**[01:37]** Então, o que eu vou acabar fazendo aqui para cada fluxo? Eu vou criar uma pastinha para o fluxo específico, então eu vou chamar aqui de authorization code flow e aqui dentro eu vou colocar o meu diagrama de sequência. Inclusive, eu vou colocar duas coisas aqui dentro. Eu vou colocar... authentication code ponto WSD. Essa extensão aqui é do plain to EMI. Essa extensão aqui é do plain to EMI, que é uma ferramenta que eu gosto de utilizar.

**[02:23]** Você pode utilizar ela fora do VS Code também, mas tem um plugin aqui do VS Code, a gente consegue usar o EMI para poder fazer os diagramas e não precisa nem de nada visual, aqui com essa linguagem aqui a gente já consegue fazer a modelagem e até gerar a imagem, a representação disso. Então, isso é bem legal, é uma forma bem interessante de você não ter que trocar de ferramenta para poder fazer o UML da vida. Tem como você fazer outras coisas também que não é só a UML. E a partir disso, tenho aqui a imagem, acho que eu não preciso nem copiar a imagem que eu já tenho aqui nas minhas coisas, eu posso ativar aqui a opção de exportar o diagrama em PNG.

**[03:11]** Então, ele vai colocar aqui na pasta de output, eu vou copiar ela para cá. Então, eu quero aqui nessa aula que a gente entenda a teoria para depois a gente fazer na prática. O diagrama vai ser melhor se a gente veja a imagem. Será que está um pouco pequeno? Acho que aqui melhorou um pouquinho para que você entenda o processo. Então, nós temos o usuário como o resource warner, lembrando aqueles pilares lá do OAuth2. Ele quer acessar um projeto, uma aplicação qualquer dentro do nosso ecossistema de aplicações empresariais, dentro das nossas aplicações.

**[04:01]** Então, ele vai lá e acessa a aplicação, vamos supor que seja o Gmail. O user agent vai ser o próprio browser. Eu não estou autenticado no momento, o que vai acontecer? Ele vai redirecionar para o servidor de identidade. Ou melhor, aqui ainda ele está colocando que eu estou acessando o browser e aí eu vou ter acesso ao Gmail, a aplicação em si. A aplicação vai ver que nós não estamos autenticados, então ela vai requisitar uma autorização de acesso ao nosso Authorization Server. Nesse caso aqui vai ser o próprio Key Cloak. Então, imagina, eu acessei o browser, redirecionou lá para o domínio do Gmail, o Gmail vai redirecionar para o domínio que a gente colocou o Key Cloak.

**[04:55]** Uma vez dentro desse Authorization Server, vai aparecer para o usuário que é a tela de login. Então, exibiu lá o formulário de login, ele forneceu as credenciais, onde eu estou mostrando aqui o mouse. Aí eu posso ter uma tela de consentimento, isso aqui é opcional. Uma coisa que nós temos que ficar cientes é que eu posso ter administração aqui do Key Cloak, às vezes não preciso nem necessariamente liberar a administração, mas eu posso, às vezes, ter um cenário que tem terceiros criando clientes aqui dentro do Key Cloak. Então, essa tela de consentimento seria mais para esse cenário que eu tenho terceiros e eu preciso informar isso muito bem ali para o usuário, para ele ficar ciente de quem está querendo acessar os recursos em nome dele, que é aquilo que a gente estava falando lá atrás.

**[05:51]** Mas quando eu tenho somente um ambiente controlado dentro ali da minha empresa, com as várias aplicações, cada cliente nosso é confiável, ele é conhecido, então, não precisaria dessa tela de consentimento. Mas uma vez que o usuário consentiu ou não existe a tela de consentimento, a requisição é enviada ali de volta para o Key Cloak, aí o Key Cloak vai redirecionar do endereço dele para o endereço do client, pode ter um endereço específico, enviando o que a gente chama do Authorization Code, o código de autorização. Então, esse código de autorização vai ser o código que a gente depois vai trocar pelo Access Token, para a gente poder, de fato, estar ali em posse desse token e permitir comunicar-se com outras aplicações do nosso ecossistema.

**[06:50]** Então, uma vez que bateu aqui, aí eu vou enviar uma requisição de volta, olha, Key Cloak, isso acontece ali por debaixo dos panos, o usuário não vê, é muito rápido. Você me dá o token de acesso, que é o código de autorização, aí o Key Cloak, obviamente, vai fazer algumas validações, aí ele retorna esse token de acesso, pode retornar também o ID Token, se a gente quiser, beleza. Aí a minha aplicação aqui, se ela for uma aplicação somente SPA, ela vai guardar essas informações ali do Access Token, do ID Token em um cookie, em um cookie seguro. Se for uma aplicação convencional da web, que tenha lá o servidor, monta-se a sessão localmente com essas informações.

**[07:35]** Beleza, uma vez que eu tenho isso, então, eu estou autenticado nessa aplicação cliente e eu posso me comunicar com as outras aplicações usando esse token de acesso que a gente obteve. Então, o fluxo é exatamente esse. O legal de trabalhar com esse fluxo é que justamente ele pode ser aplicado em aplicações convencionais da web que rodam lá do servidor, aplicações cliente e até aplicações mobile. Ele tem um alto nível de segurança porque a autenticação acontece dentro do ambiente do Key Cloak, porque o usuário é redirecionado para lá e quando acontece esse redirecionamento, eu não estou expondo esse token de acesso ali na URL, porque tem um outro fluxo de autenticação que o Key Cloak não retorna o código de autorização para você poder trocar pelo código de acesso.

**[08:32]** Ele já retorna com o código de acesso. Então, isso é muito perigoso. A gente vai falar desse outro método depois. Mas então, como a gente só tem esse código de autorização e ele tem um tempo de validade muito curto e tem algumas questões que a gente pode implementar de segurança, se torna eficiente, mas seguro para que a gente obtenha esse token de acesso. Então, essa aqui é a nossa ideia diante desse fluxo. Na próxima aula, o que nós vamos fazer? Inclusive, eu já vou até mover esse carinha para cá. A gente vai criar uma pastinha, inclusive eu vou fazer nessa aula, não quero que ela seja técnica, mas eu vou mover para cá. Nós vamos criar a lógica desse authorization code, ou seja, aplicando essa teoria aqui no Node.js.

**[09:23]** A gente não vai usar nenhuma lib adicional, a gente não vai usar nada que o Key Cloak tem. Inclusive, tem até algumas integrações interessantes para o Node.js. A gente vai usar tudo na mão mesmo para ver como que isso acontece. Então, pessoal, vamos seguir na nossa saga. É isso aí e até a próxima.

---

← [Criando base do projeto Node para montar os fluxos](../m05-fluxos-de-autenticacao/f328-m05-a02-criando-base-do-projeto-node-para-montar-os-fluxos.md) · [Criando redirecionamento para o Keycloak](../m06-fluxo-de-auth-authorization-code/f328-m06-a02-criando-redirecionamento-para-o-keycloak.md) →
