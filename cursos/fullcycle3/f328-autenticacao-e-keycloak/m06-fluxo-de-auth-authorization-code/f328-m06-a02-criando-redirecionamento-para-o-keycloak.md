---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Fluxo de auth - Authorization Code"
aula: 2
titulo: "Criando redirecionamento para o Keycloak"
duracao: "11:36"
status: transcrita
conteudo_id: 10939
video_id: "0321140a-4bb2-4941-9fb2-b614409087e9"
temas: []
---

# Criando redirecionamento para o Keycloak

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Fluxo de auth - Authorization Code](f328-m06-fluxo-de-auth-authorization-code.md)

← [Teoria do Authorization Code](../m06-fluxo-de-auth-authorization-code/f328-m06-a01-teoria-do-authorization-code.md) · [Trocando um authorization code pelos tokens](../m06-fluxo-de-auth-authorization-code/f328-m06-a03-trocando-um-authorization-code-pelos-tokens.md) →

## Transcrição

**[00:00]** Salve, Deus! Beleza? Continuando essa saga aqui no Kikloke, agora vamos para a prática do authorization code. Nós temos a nossa aplicação aqui, a Express, com tudo que a gente precisa, a princípio, para poder trabalhar. Então, vamos começar aqui a trabalhar no nosso index.ts até para poder facilitar a execução disso aqui. Eu vou colocando dentro dos scripts aqui do package.json. Então, vou colocar assim, autorization code. E aí, eu vou apontar isso aqui para o ponto barra, authorization code, traço flow, barra src. E a gente vai colocando todos os outros fluxos.

**[00:47]** Aqui fica fácil para poder rodar, mantendo uma NodeMod apenas ali. Então, ao rodar aqui novamente, na verdade, não tenho start, eu tenho que fazer com run, authorization code. Beleza. Só para ver se está ok aqui. Hi, there está ali. Está. Então, vamos imaginar que a gente está querendo acessar essa aplicação aqui, nós não estamos autenticados. Lembrando o que a gente tem que fazer. Vamos até deixar o fluxo aberto aqui do lado. Inclusive, ele ficou tão pequeno. Estou acessando o browser, ele redirecionou para cá. Eu não estou autenticado? Então, eu tenho que redirecionar para o QCloak.

**[01:38]** Então, eu vou criar aqui. A gente ainda não vai ter que uma... Eu vou criar uma lógica nessa aula para ver se eu estou autenticado ou não. Depois a gente faz isso. Eu tenho que ter aqui pelo menos um endereço, que vai ser um barra login. Eu redireciono lá para o QCloak. A nossa ideia é justamente essa. Então, eu tenho que montar aqui essa requisição. Então, na verdade, o endereço que nós temos que criar aqui vai ser o seguinte, vai ser bem parecido com aquele que nós fizemos lá na API. Eu vou até copiar ele aqui. Aqui eu não tenho que digitar tudo. Então, vai ser o localhost na porta 8080, barra realms, o realm que a gente quer acessar, barra protocol, openid, connect, barra alph, ao invés do token.

**[02:35]** Além disso, eu preciso passar uma carry string com as informações ali referentes ao client que eu quero acessar. Ao client que eu quero me autenticar. E qual é a URL de redirecionamento. Então, para ficar fácil, para não ficar adicionando aqui uma interrogação e ficar bem grande esse negócio, vamos criar aqui uma variável que eu vou chamar de loginParents. Aí eu vou usar aqui o tipo URLSearchParents, porque isso já transforma para mim daquela carry string ali, eu só tenho que passar um objeto JavaScript. Então, o meu clientId vai ser o fullcycle-client, que é aquele client que nós criamos lá dentro do realm.

**[03:24]** O endereço de redirecionamento, a gente vai criar aqui uma outra rota para poder capturar o resultado ali da autenticação, que vai ser barra callback. Poderia usar o próprio login, mas a separação aqui vai tornar o nosso exemplo mais fácil de entender. Temos também o responseType. O responseType é igual a code. Então, isso aqui que na verdade está definindo o que o fluxo é o authorization code, porque isso aqui pode ser outro valor, aí o que o Cloak retorna é outra coisa para a gente. Lembra lá daquele scope? OpenID, eu quero usar ele aqui também para que a gente tenha acesso ao ID token.

**[04:15]** Beleza, a partir disso aqui, agora eu chego aqui no final, posso usar aqui uma anotação para interpolar essa variável. Vou usar aqui a crase. Aí aqui eu posso colocar a interrogação, mas o compiler já matou aqui a charada. Fazendo um true string, ele pega ali e vai fazer a geração da URL. Inclusive, vamos fazer aqui um console.log e eu posso fazer um redirect para esse endereço. Então, vamos acessar aqui o barra login. E o meu Cloak não está rodando, aí não adianta.

**[05:06]** Deixa eu abrir aqui mais uma aba, vou jogar isso aqui como o QCloak. E aí eu tenho que entrar na pastinha QCloak, porque eu joguei o banco de dados e com tudo lá. Aí deixo ele rodando aqui, e aqui está onde nós estamos manipulando. Mas a URL que foi gerada, aí ele foi adicionando ali aquela string com client-id, aí tem o redirect que foi codificado aqui foi feito ali um code da URL com a porcentagem ali nos caracteres especiais, o response type code, o scope open-end, beleza. Eu acho que ele já subiu tudo aqui. Então, vamos lá.

**[05:54]** Eu vou fazer aqui o barra login. E o meu parâmetro de, o meu redirect URI está errado? Deixa eu ver se eu coloquei... O meu redirect URI está ok. Lá dentro do próprio QCloak, vamos olhar o client, que eu estou logando como master só para dar uma olhada, não estou fazendo o login ainda. Um detalhe importante, por isso que eu fui olhar aqui, nas configurações de acesso desse client, eu posso passar a URL válida de redirecionamento, isso aqui com o barra asterisco, isso serve muito para desenvolvimento, porque eu posso redirecionar para qualquer lugar, mas em produção é bom que você coloque aqui a parâmetro de URL válido, não coloque aqui apenas o endereço, você não precisa colocar necessariamente o endereço completo, você pode passar aqui no root URL, que é o que está faltando.

**[07:06]** Eu vou colocar o localhost na porta 3.000 e aqui eu poderia passar somente o callback, mas eu vou deixar aberto para ficar mais fácil. Depois, se eu perder esse banco de dados e tiver que fazer de novo, fica mais simples, mas o importante que você coloque é tanto no web.oranges, que a gente não está usando aqui a questão do logout, mas no web.oranges e no redirecionamento, os seus paths válidos. A diferença entre um e outro, estou aproveitando aqui o momento, é que aqui vai ser a URL válida de redirecionamento e o web.orange é quando ele está tentando fazer algum acesso ao próprio Key Cloak, então isso aqui funciona como um CORS, então é importante que você coloque isso em produção.

**[07:54]** Beleza, vamos fazer aqui o //login e ele ainda não está me permitindo acesso. Será que eu salvei aqui? Ah, não salvei, né? Eu fui explicar outras coisas e acabei não salvando. Agora sim, salvou. localhost na porta 3.000, //login. Então, está aqui o meu formulário. Observe a URL que foi gerada. Muito importante que a gente veja isso aqui. Vamos acessar de volta. Então, eu tenho a URL, que é aquela URL que nós programamos para poder acessar com todos os parâmetros aqui da Kerry String. Então, nós vamos nos autenticar no Key Cloak, nesse client, e aí esse método de autenticação, como a gente está batendo no Key Cloak, quando eu me autenticar, é gerado uma sessão dentro do próprio servidor do Key Cloak, através aqui do browser.

**[08:59]** Isso significa que se eu tiver que acessar um outro client, eu não vou me precisar autenticar novamente, porque eu já estou autenticado por conta dessa sessão que foi gerada. Então, o authorization code é bom, porque eu não perco o single sign-on. Eu consigo utilizar ele sem fazer nenhuma configuração, nada além do que o próprio... como o próprio fluxo de autenticação funciona. Beleza. Então, pessoal, eu vou até tirar... ou assim, eu não tiro aqui. Eu vou deixar o console.log aí, que vocês podem brincar para poder fazer outras coisas. Eu não quero mexer aqui com outras questões para a aula não ficar grande.

**[09:45]** Está bom essa configuração que a gente fez ali. Foi lá no Key Cloak também e vi um detalhe muito importante, que é o root URL, que a gente não precisou criar. O Key Cloak não exige que você crie no momento de criar um client, porque ele não é obrigatório também. Eu poderia trabalhar com outros fluxos de autenticação e essa informação aqui seria totalmente relevante, mas para o authorization code precisa dessa informação aqui, porque nós não colocamos a URI válida aqui para o Key Cloak poder fazer a validação, porque ele faz a validação que ele não vai permitir que seja redirecionado, que o endereço não cadastrado aqui seja válido, que eu possa adicionar vários.

**[10:32]** Então, esse ponto é importante. E tem outro detalhe em relação ao Client ID que a gente vai ver depois também, é que eu posso ter um Client Secret e aí esse fluxo normalmente é usado ali back-end, porque aí é mais seguro, mas o legal de você trabalhar com o authorization code é que veja, a gente não está expondo nenhuma informação sensível para poder fazer esse fluxo de autenticação. Ele é seguro sem expor nada do Client, ele pode ter um Secret. Eu poderia expor ele aqui, mas aí faria sentido nenhum para uma aplicação que está disponível na web. Na próxima aula a gente faz aqui o callback e entende como que nós vamos terminar aqui o processo.

**[11:23]** Eu não vou nem fazer o login nessa aula para a gente poder depois pegar lá o código de autorização e trocar pelo access token e pelo ID token também, como a gente está fazendo aqui um scope do OpenID. Então, pessoal, é isso aí e até a próxima.

---

← [Teoria do Authorization Code](../m06-fluxo-de-auth-authorization-code/f328-m06-a01-teoria-do-authorization-code.md) · [Trocando um authorization code pelos tokens](../m06-fluxo-de-auth-authorization-code/f328-m06-a03-trocando-um-authorization-code-pelos-tokens.md) →
