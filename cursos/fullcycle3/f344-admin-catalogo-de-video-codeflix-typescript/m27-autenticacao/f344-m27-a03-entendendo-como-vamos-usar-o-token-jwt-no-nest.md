---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Autenticação"
aula: 3
titulo: "Entendendo como vamos usar o token JWT no Nest"
duracao: "10:38"
status: transcrita
conteudo_id: 12207
video_id: "e752d811-86fe-45b2-a55e-73a8539b073c"
temas: []
---

# Entendendo como vamos usar o token JWT no Nest

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Autenticação](f344-m27-autenticacao.md)

← [Configurando o Keycloak](../m27-autenticacao/f344-m27-a02-configurando-o-keycloak.md) · [Primeiro exemplo de autenticação JWT no Nest](../m27-autenticacao/f344-m27-a04-primeiro-exemplo-de-autenticacao-jwt-no-nest.md) →

## Transcrição

**[00:00]** Salve, Daz, beleza? Continuamos a nossa saga aqui no nosso CodeFlix, nosso time do catálogo. Depois de a gente configurar o KeyCloak na aula anterior, criar ali um usuário e conseguir gerar um token JWT a partir dele, o nosso KeyCloak já está funcionando, eu quero que você entenda como que a gente vai usar esse token, como que nós vamos validar a autenticação para que a gente possa seguir com o processo. Então, bora lá. Só para relembrar o que a gente fez na última aula, nós geramos aqui um Docker Compose do KeyCloak, bem simples, não tem preocupação nenhuma com banco de dados. E aqui com o REST Client, criamos uma requisição para poder gerar novos tokens, e a gente acabou utilizando o HostDocker interno, que é o endereço único para que os containers possam se comunicar.

**[00:55]** Uma vez que eu estou usando o DevContainer do VS Code, ele está fazendo a requisição, antes de ele fazer a requisição fora do ambiente do container, ele está fazendo a requisição para dentro do ambiente do container e colocar o host, ele não sai, ele não consegue se comunicar com o KeyCloak, por isso que eu fiz essa habilitação de colocar o HostDocker interno, eu fiz aqui tanto no Dev quanto no Compostal Commit para vocês poderem pegar as modificações que foram simples. Então, uma vez que a gente tem posse desse token JWT, vamos dar uma olhadinha no que a gente tem exatamente nesse token. Eu vou inspecioná-lo com a famosa ferramenta JWT.io. Então, ao jogar aqui, nós temos a primeira parte, que é o header, que nós temos informações sobre qual tipo de token, que nós temos outras variações do JWT, e qual é o algoritmo de criptografia.

**[01:55]** Isso aqui muda muito a forma como a gente vai trabalhar com esse token, mas daqui a pouco a gente volta aqui. Aí tem o payload, que é bem grande, porque é um token, vou colocar assim, de respeito, ele tem informações, no mínimo, vamos colocar assim, não são completas, porque isso depende de como você vai configurar as informações de autenticação, você pode aumentar o nível de segurança e outras coisas mais, mas aqui ele tem informações mínimas, básicas, para poder garantir segurança. Tem o tempo de expiração do token, tem quem fez a emissão dele, aqui está o nome do client que nós criamos na aula anterior, para poder fazer a autenticação.

**[02:43]** Aqui nessa parte, nós temos as permissões do usuário em relação ao painel administrativo, o que ele pode fazer no Kiklow, e outras permissões também. E aqui a gente vai acabar adicionando a permissão administrativa do nosso Codefix, somente se ele tiver essa permissão que ele vai poder acessar, e daqui para baixo nós temos informações específicas do usuário, como o ID dele lá dentro do Kiklow, o nome de usuário, e-mail e tudo mais. E aqui abaixo, como funciona esse algoritmo criptográfico. Então, eu consigo lidar com esse token aqui se eu quisesse extrair as informações? Sim, o token JWT são três pedaços que estão codificados com o Base64.

**[03:31]** Então, qualquer pessoa consegue extrair essas informações, ela só não consegue verificar e esse token realmente foi emitido pelo Kiklow, porque a princípio nós não temos a chave criptográfica aqui, mas pelo tipo de algoritmo de criptografia que o Kiklow utiliza por padrão, isso aqui vai ser muito benéfico para que a gente não precise dele para poder validar se esse token é válido ou não. Se a gente estivesse utilizando, porque existem vários aqui, se eu estivesse utilizando, por exemplo, o HS256, que é apenas uma chave, aí complica, porque quem tem posse dessa chave consegue tanto verificar se o token foi emitido por essa própria chave e emitir novos tokens.

**[04:19]** Então, se a gente usasse esse que é muito utilizado para mostrar exemplos ou para aplicações menores, a gente estaria abrindo brechas de vulnerabilidade, porque eu estaria compartilhando essa chave com os meus microserviços, mas ao utilizar o RS256, nós vamos ter aqui uma chave assimétrica, o que vai gerar um certificado que vai ter a parte pública e a privada. A parte privada desse certificado vai ficar em posse somente do Kiklow, porque ele que emite esses novos tokens, então ninguém vai conseguir emitir novos a não ser ele, e o público pode ficar qualquer um, pode vazar, a única coisa que vão conseguir fazer é ver se um token foi gerado pela chave privada, se tem como ter essa garantia.

**[05:18]** Então, em posse dessa chave pública, eu consigo validar a autenticidade desse token. Claro que para poder validar a autenticação, posso verificar outras informações aqui também, mas a primeira informação é essa, a verificação mais primordial. Então, o que a gente vai acabar fazendo é pegando essa chave pública e colocando no Nest, e ele vai conseguir receber o token e não tem que fazer nenhuma comunicação com o Kiklow, que seria muito ruim. A cada nova request, ele tem que fazer uma requisição HTTP para poder fazer uma validação. Eu tenho isso no... Eu tenho um endpoint que eu posso utilizar? Sim, tem um endpoint de user info, eu posso passar o token e fazer essa verificação, mas aí iria gerar problemas como dupla latência e diminuir a carga de requisições que eu estou recebendo, porque vai demorar muito mais as minhas respostas.

**[06:18]** Nós temos um cenário mais complexo, que seria... Espera aí, eu pego cada... Então, eu pego esse certificado público e passo para os meus microserviços, mas e se acontecer desse precisar mudar, por acontecer alguma outra questão, e isso é legítimo? Então, se eu tiver uma malha muito grande de microserviços ali, fica complicado também replicar isso para todo mundo, ter que reiniciar todo mundo. Aí nós podemos utilizar aquele pattern muito conhecido com microserviços, que é o API gate. Nós temos muito material aqui no Full Cycle. Eu poderia colocar ali um API gate que se conecta com o Kiklow. Então, toda requisição que está chegando, toda requisição que é feita, passa pelo API gate, e ele trata de fazer essa validação.

**[07:12]** Então, o nosso microserviço não precisa se preocupar com a verificação da autenticidade do token. Ele recebe esse token, pode verificar aqui outras informações, mas ele sabe que se ele está recebendo aqui o token, está tudo ok, está tudo certo. E aí, como nós temos aqui um servidor de Open End Connect, o Kiklow expõe um endpoint em que esse certificado público, isso é público, ele expõe esse endpoint lá que tem o certificado público, o API gate se conecta, e ela fica sempre vendo ali se tem novas informações e tal. Ela sabe como o Kiklow está se comportando para que ela faça esse papel de verificação do token, pode fazer outras verificações também.

**[08:01]** Então, dê uma olhada nos dois módulos que a gente tem no curso de API Gateway e de API Gateway com Kong e Kubernetes, que mostra também como utilizar o Kiklow para poder fazer essa autenticação. Então, nós temos várias formas de trabalhar com isso, nós vamos trabalhar justamente colocando o certificado público ali no nest. Onde que esses certificados do Kiklow ficam? Você vai aqui em Settings, aí tem uma aba bem grande, eu acho que vou reduzir um pouquinho, só para poder ficar um pouco melhor, senão o layout vai ficar muito quebrado aqui. Então, aqui nós temos essas configurações das chaves criptográficas. Então, olha só, está vendo esse RS-256 aqui?

**[08:49]** É justamente o nosso certificado. Então, eu tenho a parte pública, que é esse certificado aqui, então, eu poderia jogar ele para cá. E tenho a parte privada, que é onde está esse certificate aqui. E aí, o certificado é um pouquinho maior. Então, eu joguei para cá. Vamos tentar pegar um novo token. Eu acredito que tenha que jogar um header ali nesse certificado, mas vamos brincar de jogar esse novo token aqui. Para ver se ele vai validar.

**[09:37]** A gente tem que passar aqui um header com aquele certificado, como é multilinha, você tem que passar aqui um begin certificate. E aqui no final vem o end. Eu não lembro de cabeça exatamente como que a gente passa essas informações, mas a gente vai acabar mexendo com isso. Mas para verificar se esse token aqui é válido, eu passo esses dois. Tem que ter a posse dos dois certificados. A questão é que nós, como Néstima, vamos ter acesso apenas ao certificado público.

**[10:22]** Então, eu vou conseguir apenas ver se ele foi emitido pelo QCloak. Porque a gente pegou isso de lá. Principalmente o QCloak vai conseguir gerar novos tokens, pessoal. Então, vamos seguindo a nossa saga. É isso aí. Até a próxima.

---

← [Configurando o Keycloak](../m27-autenticacao/f344-m27-a02-configurando-o-keycloak.md) · [Primeiro exemplo de autenticação JWT no Nest](../m27-autenticacao/f344-m27-a04-primeiro-exemplo-de-autenticacao-jwt-no-nest.md) →
