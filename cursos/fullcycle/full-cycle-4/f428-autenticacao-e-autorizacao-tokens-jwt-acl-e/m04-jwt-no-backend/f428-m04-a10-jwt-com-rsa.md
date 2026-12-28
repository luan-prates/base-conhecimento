---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "JWT no backend"
aula: 10
titulo: "JWT com RSA"
duracao: "13:59"
status: transcrita
conteudo_id: 15663
video_id: "5bba824f-249b-40a8-aaf5-858da5db4191"
temas: []
---

# JWT com RSA

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [JWT no backend](f428-m04-jwt-no-backend.md)

← [Algoritmo none](../m04-jwt-no-backend/f428-m04-a09-algoritmo-none.md) · [Tipos de clientes WEB](../m05-jwt-em-clientes-backend/f428-m05-a01-tipos-de-clientes-web.md) →

## Transcrição

**[00:00]** Até o momento nós estamos usando esse HS256, que é o HMAC mais o SHA256, que tem a chave secreta que garante a nossa assinatura. E obviamente a chave secreta tem que ser muito mais forte que esse secret aqui, isso aqui seria muito fácil de ser adivinhado. Mas com esse algoritmo, nós já conversamos lá atrás, se eu tiver um cenário que eu tenho o backend de autenticação, vamos chamar ele aqui de backend 1, e outro, melhor, mais de um backend, e eu tenho alguns fronts, ou um front, então esse front acaba pegando esse token, e aí para ele poder pegar as informações aqui do backend 2 e 3, ele vai precisar passar o token.

**[01:00]** Como que essas duas aplicações vão verificar se o token é válido com esse algoritmo HS256? Ou eu compartilho a minha chave secreta e eu já estou tornando a minha autenticação mais segura Porque se eu sou o dono, se eu estou emitindo os tokens Eu tenho que guardar esse segredo a sete chaves, só eu posso ter Então isso aí já tornaria a nossa mente mais insegura Ou eu faço com que eles façam uma chamada sempre HTTP para cá, para poder fazer essa validação. Aí eu estou criando aqui um ponto único de falha, aumentando a latência de comunicação, porque veja, toda vez que eu faço uma chamada do front-end para as aplicações, antes delas processarem o que tem que ser processado, vai ter que fazer a chamada HTTP para o microserviço 1?

**[01:51]** Enfim, então isso não é eficiente. Então esse algoritmo aqui serve para um cenário que você tenha ali algo mais simples, o seu front-end com back-end, pode ter até mais aplicações, mas um cenário mais simples. Um cenário onde você tem múltiplas aplicações se comunicando e elas vão usar aquele token JWT, vão passar de um para o outro. Nós não podemos usar o HS256. É aquela questão, você pode até usar, e eu já vi empresas que fazem esses HTTPs lá para aplicação de autenticação. Isso gera um gargalo imenso, né? Mas enfim, questão que nós temos o RS-256, que já foi falado aqui no curso, que vai ser justamente RSA mais o SHA-256, que vai acabar gerando dois certificados, certificado público e certificado privado.

**[02:52]** Então, eu que sou o back-end, que estou cuidando de emitir os tokens, só eu tenho acesso ao privado. Isso é que eu tenho que guardar as sete chaves, ninguém pode ter acesso a esse certificado. Mas o certificado público, ele pode ser compartilhado entre as minhas aplicações, não importa quais sejam. Sejam os meus back-ends, sejam os meus front-ends. Esse certificado público, ele pode vazar. Quem pegá-lo vai apenas conseguir verificar se o meu token é realmente válido. Que legal, né? Então não tem problema nenhum. Aí eu tenho uma independência maior, que eu não preciso fazer com que esses dois aqui, eles façam uma chamada pro meu ALF. Eles mesmos conseguem garantir que o token é válido. E aqui também nós temos a possibilidade de gerar um certificado com uma criptografia mais forte, fazendo com que se alguém for tentar fazer um brutal forcing, vai se gastar dezenas de anos para poder tentar adivinhar o certificado privado.

**[04:03]** Então é isso que a gente vai fazer agora. Agora, eu quero falar não somente do uso desse certificado para esse contexto do JWT, mas talvez você já tenha usado essa duplinha aqui para alguma coisa aí na sua carreira. Vou dar um exemplo. Se você tem uma VPS, você alugou um servidor em qualquer cloud da vida e você quer acessar o servidor via SSH. Vai ser o mesmo princípio. Você vai gerar certificado público e privado. Você vai pegar o certificado privado e jogar lá na sua VPS. E aí quando você roda o comando SSH ou usa qualquer software, você joga ali o certificado privado e aí a VPS lá vai validar opa, é, realmente quem está acessando está com um certificado que bate com o público então aqui está um cenário, que é o mesmo.

**[05:06]** Também no GitHub, a gente pode fazer toda a manipulação dos nossos repositórios através do HTTPS mais a senha, mas eu posso utilizar em contrapartida o SSH também. Então você gera seu dupla de certificados, coloca o público lá no GitHub, o privado fica na sua máquina, aí você vai colocar lá um Git, Remote Edge, Orange, coloca SSH, 2.0, enfim. Aí toda vez que você faz aqui o Git, você tem posto o certificado privado, um Git Push, um Git Pull. Esse certificado privado está sendo batido com o público, mas ele fica somente em sua posse. Então isso é mais comum do que a gente imagina. Vamos fazer essa implementação aqui agora.

**[05:59]** A primeira coisa que eu vou fazer é gerar um novo certificado. Primeira coisa que eu vou fazer é gerar um novo certificado, tá? No Linux já tem aqui o OpenSSL. Se você não tiver na sua máquina, você pode fazer a instalação dele. Então, eu vou gerar um certificado RSA e vai ter a saída aqui do certificado privado com 1048 bits. Para esse caso do JWT, o mínimo recomendado é 2048 bits. Se você quer muita força, o certificado mais forte ainda pode usar 4096. Então, ele vai gerar aqui o certificado privado. Agora, nós vamos rodar aqui um outro comando. privado, agora nós vamos rodar aqui um outro comando a partir desse certificado privado, nós vamos rodar o público, melhor gerar o certificado público. Então pronto, temos aqui os dois pontos PEN. São arquivos de texto que tem aqui o conteúdo certificado público sempre é bem menor.

**[07:07]** Aí a forma de usá-lo na nossa aplicação para trabalhar com a biblioteca do JWT, eu posso usar o arquivo lendo o arquivo, mas eu considero que isso é ineficiente, porque nós podemos pegar o conteúdo desse certificado e jogar para variáveis de ambiente. Eu tenho aqui já duas variáveis já prontas que eu vou jogá-las aqui. Então, o que você vai fazer? Pega aquele conteúdo ali, toda nova linha você vai acabar colocando um barra N. Então tem o barra N ali depois, que isso aqui é como se fosse uma tag, que ela está marcando onde que inicia o conteúdo do certificado, lá no final vai ter o end.

**[07:57]** Está vendo? Então a gente vai ter sempre os barra n aqui. Se eu fizer aqui a pesquisa, no meio aqui tem outro barra n, aí tem mais um barra n, e aí vai ter o barra n do final. Você pode usar também o exemplo do próprio curso. Então, eu coloquei nessas duas variáveis aqui. O que a gente vai acabar fazendo agora é no nosso serviço de autenticação, na geração do token, aqui vai ser a chave privada. Mas agora eu preciso falar o meu algoritmo. Meu algoritmo vai ser o RS256, porque ele trata aqui por padrão HS256.

**[08:51]** Na hora de fazer a verificação do token, nós vamos passar o certificado público, que a minha aplicação já tem ela ali. Agora aqui eu passo o RS256. Então, vou fazer a mesma coisa para o Refresh Token. Então passo aqui o certificado público, o algoritmo, RS-256. Na verificação, aqui RS-256 e a chave pública. Pode ser que em determinadas linguagens de programação, porque eu não consigo falar de todas, mas pode ser que algumas linguagens trabalhem com a le, a maioria das linguagens funcionam dessa forma. Você armazena exatamente assim e fica muito prático, né? Que eu não preciso ficar armazenando arquivo, ficar colocando controle de versão, algo assim.

**[09:52]** Isso torna bem mais eficiente via variável de ambiente. Beleza. Então agora, vamos executar aqui lpm run dev e vou gerar um novo token JWT a gente vai ver que agora o token ele tem um tamanho bem maior vamos jogar ele pra cá colocar aqui no decoder. Olha o tamanho da assinatura, exatamente por conta do próprio certificado privado. Então aqui como ele já sabe que é RS-256, aí eu tenho que jogar a minha public key aqui para que ele consiga fazer a validação. Então a gente pode pegar aqui o conteúdo, na verdade eu excluí o arquivo, podia ter esperado, inclusive eu joguei um 1 aqui na frente.

**[10:59]** Vamos ver se ele vai aceitar isso aqui. Então eu jogo para cá, aí aqui esses barra n's tem que ser removidos. Só acho que o certificado público é menor. Então está válido. Vamos gerar então um novo token aqui. Vou poder fazer o teste agora na nossa aplicação. Então vou passar esse novo token para cá e aí eu consigo acessar os meus endpoints, inclusive posso até testar também na parte de usuários, passar o token pra cá. Tá tudo funcionando, né?

**[11:50]** Então esse certificado público pode ser passado para qualquer outra aplicação. É muito fácil passar via variável de ambiente. No caso, se eu estiver trabalhando com arquivos, a diferença é que aqui eu tenho que ler o conteúdo do arquivo e passar o conteúdo aqui ao invés da variável de ambiente. A diferença é essa. Então, isso tornaria mais burocrático, né? Porque a variável de ambiente está muito simples. Até mesmo por poder trabalhar com testes e outros cenários, eu posso substituir esse valor por qualquer coisa que eu quiser. Fica muito fácil.

**[12:37]** Você vai ver esse RS256 em cenários também, eu já tinha falado de API Gateway, ou de servidores de identidade, vamos trabalhar ali com o conceito de Single Sign-On, aqui você vai ter, no caso, um API gateway, ela vai autenticar todas as APIs para dentro. Então, ela que vai fazer esse trabalho, mas sempre vai ter um servidor de identidade, inclusive conectado com ela. Aí, o servidor de identidade detém a chave privada e compartilha a chave pública com a API gateway e ela fica validando os tokens.

**[13:24]** Mas nesse servidor de identidade aqui, você está delegando a ele todo o serviço de autenticação. A gente tem ferramentas como o Key Cloak, as próprias clouds também disponibilizam esse tipo de ferramenta. Você delega ali toda a parte de usuários, autenticação, autorização para essas ferramentas. Então, é óbvio que a gente vai ter muitas aplicações comunicando com ela e elas vão precisar ter essa independência de validar se o token JWT é válido. Você compartilha a chave pública também.

---

← [Algoritmo none](../m04-jwt-no-backend/f428-m04-a09-algoritmo-none.md) · [Tipos de clientes WEB](../m05-jwt-em-clientes-backend/f428-m05-a01-tipos-de-clientes-web.md) →
