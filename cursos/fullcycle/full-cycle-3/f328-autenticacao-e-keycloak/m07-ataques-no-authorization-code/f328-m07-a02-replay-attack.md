---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Ataques no authorization code"
aula: 2
titulo: "Replay attack"
duracao: "10:10"
status: transcrita
conteudo_id: 10976
video_id: "9cbfe407-6aac-4d88-8ecd-10944c4e4d14"
temas: []
---

# Replay attack

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Ataques no authorization code](f328-m07-ataques-no-authorization-code.md)

← [Sobre riscos de seguranca e a importância de ter fundamentos](../m07-ataques-no-authorization-code/f328-m07-a01-sobre-riscos-de-seguranca-e-a-importancia-de-ter.md) · [Replay attack e nonce](../m07-ataques-no-authorization-code/f328-m07-a03-replay-attack-e-nonce.md) →

## Transcrição

**[00:00]** Salve, Devs. Beleza? Continuando essa saga aqui no Kikloke, nós vamos começar a trabalhar vendo alguns tipos de ataques que a gente tem que se precaver na autenticação. E, basicamente, os ataques que nós vamos ver aqui durante esse capítulo são ataques em nível de rede. Então, vão ser chamadas que podem ser feitas tanto lá para o Kikloke quanto para a nossa aplicação. E os atacantes podem conseguir pegar os tokens de acesso. Pegou o token de acesso, aí pronto. Como diria o outro, daniscou tudo. Nós vamos começar aqui por um ataque e talvez você não tenha percebido que isso é possível e você vai ficar impressionado que é tão simples de ser...

**[00:50]** Na verdade, não é simples de ser feito, mas o que vai ser feito vai ser simples. Então, vamos imaginar o seguinte, pegando lá o processo nosso de login. A gente já viu que, primeiro, acessa o barra login na nossa aplicação, redireciona para o Kikloke, aí tem formulário de autenticação, aí ele vai retornar para o nosso callback com o código de autorização, qualquer que seja. Aí, do callback, vai fazer a troca do token. Faz uma requisição ali e troca lá pelo ID token ou access token.

**[01:40]** Dessa forma que nós implementamos aqui, você já parou para pensar se alguém fizer um replay dessa chamada do callback. O usuário que está fazendo o login vai acabar disparando esse callback, mas vamos supor que um atacante que conseguiu fazer uma interceptação, ele faz o replay, ou seja, ele faz uma nova chamada. Será que o Kikloke consegue fazer a devolução do token? Dessa forma que nós implementamos aqui, consegue, ele vai conseguir fazer. Vem um disclaimer que eu vou fazer, que ele vem, na verdade, mas se o meu replay demorar um certo tempo, o Kikloke trabalha com a invalidação desse code.

**[02:38]** Imagina que o usuário fez a autenticação e cinco segundos depois, dez segundos depois, cinco segundos depois, dez segundos depois, o atacante fez o replay dessa chamada do callback. Então, o Kikloke vai simplesmente falar que o código é inválido porque ele já foi utilizado. No caso do replay, para o Kikloke, cada servidor de identidade pode estar implementando isso de alguma forma até mais vulnerável. No Kikloke, a gente tem que fazer ali, elas têm que ser concorrentes. Estou fazendo a chamada, estou fazendo a outra para ver se ele vai devolver o token. Então, olha só o tipo de ataque que a gente está fazendo aqui. Eu faço o replay como um atacante, eu estou na minha máquina, consegui capturar, aí não interessa, eu consegui capturar a rede da minha vítima e vi que está sendo feita essa chamada aqui.

**[03:36]** Inclusive, na verdade, a gente até poderia fazer alguma coisa na rede da vítima para que o callback não fosse para o browser, mas não batesse no server, aí eu faria apenas a minha chamada. Então, vamos ver isso aqui funcionando na prática. Eu fiz algumas modificações para que o teste nosso seja mais simples. Então, eu vou simular o processo de login, mas na hora de fazer a volta, eu não vou fazer a volta para o callback, vou fazer a volta para um barra-teste que é uma rota não existente aqui na minha aplicação, justamente para que eu faça esse callback duas vezes de forma manual para a gente poder testar esse ataque.

**[04:26]** A gente não vai simular aqui um ataque completo. Então, ele vai redirecionar para teste, não tem, vai voltar ali no browser, o Express vai falar que essa rota não existe. Nós vamos simplesmente copiar o endereço e colocar aqui no nosso arquivinho de teste, que é um arquivinho de teste aqui dentro da sourcing. Inclusive, eu acho que eu vou até deixar esse arquivinho aqui chamado de replay attack. Então, como nós estamos dentro do ambiente docker, a gente vai executar aqui dentro do nosso container, poderia até, se você tiver uma versão mais atual do Node, eu estou usando aqui a 19, que a gente utilizou mais, poderia até executar na máquina, mas como eu estou executando dentro do próprio docker, a gente vai ter que fazer aquele host docker internal, porque local host não vai funcionar na máquina, então, a gente vai ter que executar dentro da máquina.

**[05:25]** Porque local host não vai funcionar, porque não vai sair do container. Então, a gente vai copiar o endereço aqui, mudar de teste para callback, o restante é igual, e aqui eu tenho o meu código que vai executar o replay. Então, eu tenho a minha requisição 1 e a minha requisição 2. Deixa eu até alinhar isso aqui, para quem não tem muito costume com JavaScript, isso pode ser um pouco difícil de entender. Inclusive, aqui eu posso fazer um return e colocar uma barrinha aqui no final, que aqui fica um pouco mais fácil. Então, eu estou criando com o Fetch API, nativo do próprio Node, as duas chamadas, passando essa URL e usando o Promise All.

**[06:14]** Então, ele vai fazer as duas requisições de forma paralela, ao mesmo tempo. Aí, depois que eu receber o resultado, a response, a gente faz aquele JSON que está sendo feito lá no índex, poder converter o Bory para o formato JSON, o formato de objeto do próprio JavaScript. Então, como isso também é uma promessa, estou utilizando um Promise All nele também, aí é que eu recebo já os meus JSONs. Então, eu fiz isso aqui justamente para poder organizar, porque eu tenho duas chamadas para fazer a conversão. Então, aqui a gente faz um console.log e a gente vai ver, de fato, se ele vai mostrar o token de acesso para as duas chamadas.

**[07:05]** A gente está fazendo o replay. Então, no browser, eu já estou logado, inclusive, não preciso mostrar o processo de login, eu só vou colocar um barra login, ele vai gerar um novo endereço aqui para mim. Então, eu vou copiar esse endereço, obviamente, o teste não existe, o express já tornou um 404, o code ainda não foi trocado. Então, eu coloco esse endereço aqui e mudo para host docker interno para a gente poder testar com o nosso node que está dentro do container do docker. Então, aqui vem callback também. Eu posso executar esse script diretamente, utilizando o testnode, que é o node com a script.

**[07:51]** Então, a gente está executando direto, não tem nada a ver ali com o nodemon que está aqui no outro processo. Então, a gente está chamando o executável do testnode que está dentro da NodeModules, apontando para a nossa pasta o arquivo replay-ataque.ts. Então, vamos lá. Então, aqui está a segunda requisição e aqui a primeira. Então, olha só, a gente conseguiu fazer o ataque. Eu consegui gerar dois tokens, a gente consegue até ver aqui, vamos ver o finalzinho aqui, o BTA, o BTA que foi gerado para a primeira requisição.

**[08:44]** E esse outro finalzinho. Então, o qcloak, em requisições concorrentes, ele gerou o par de tokens. Na verdade, a gente, considerando aqui com o refresh token, ele gerou a tríade de tokens. Então, mais uma vez, se a gente tiver essa configuração da forma que está, olha só que código aqui, o atacante não tem acesso, porque está em um servidor, se ele fizer um replay, ele vai conseguir, da máquina dele, pegar o nosso acesso e conseguir fazer qualquer coisa com o nosso usuário.

**[09:33]** Esse é o replay-ataque. Então, olha que risco grande. Aí, para poder fazer a implementação desse ataque, aí é outra história, aí seria uma outra discussão com que a gente iria capturar a rede do usuário, ponto E. Como que isso aqui é uma vulnerabilidade no meio da nossa autenticação. Na próxima aula, nós vamos entender como que a gente vai se proteger desse tipo de ataque. Esse tipo de ataque é um tipo de ataque de rede, que a gente fala. Então, pessoal, é isso aí. E até a próxima.

---

← [Sobre riscos de seguranca e a importância de ter fundamentos](../m07-ataques-no-authorization-code/f328-m07-a01-sobre-riscos-de-seguranca-e-a-importancia-de-ter.md) · [Replay attack e nonce](../m07-ataques-no-authorization-code/f328-m07-a03-replay-attack-e-nonce.md) →
