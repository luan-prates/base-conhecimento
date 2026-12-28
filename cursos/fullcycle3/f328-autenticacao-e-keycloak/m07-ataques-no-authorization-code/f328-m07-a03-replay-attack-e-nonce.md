---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Ataques no authorization code"
aula: 3
titulo: "Replay attack e nonce"
duracao: "06:07"
status: transcrita
conteudo_id: 10977
video_id: "29543043-676f-44a6-9ab1-4cfe6f7863da"
temas: []
---

# Replay attack e nonce

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Ataques no authorization code](f328-m07-ataques-no-authorization-code.md)

← [Replay attack](../m07-ataques-no-authorization-code/f328-m07-a02-replay-attack.md) · [Implementacao do nonce](../m07-ataques-no-authorization-code/f328-m07-a04-implementacao-do-nonce.md) →

## Transcrição

**[00:00]** Salve, Deus. Beleza? Continuamos essa saga aqui no Kikloke. Na última aula, nós vimos o replay ataque, um ataque que acontece em rede. A gente viu que é possível. Se eu enviar aqui, inclusive, não só uma, mas como outras requisições paralelas, eu consigo, eu como atacante, acessar a autenticação do usuário. Eu consigo estar logado como ele. Isso representa um risco enorme aqui para a nossa segurança. E, nessa aula, eu quero que você entenda a teoria de como a gente vai se proteger desse tipo de ataque. Nós vamos... trabalhar com um conceito que é chamado de nonce, mas ele tem uma abreviação que é o number used once, ou seja, número usado apenas uma vez.

**[00:53]** Então, o que vai acontecer no nosso processo de autenticação? Inclusive, no material que está aqui presente, você vai encontrar o nonce aqui. Tudo isso que eu estou explicando aqui na aula. Quando nós formos gerar a URL de login aqui do Kikloke para poder fazer o redirecionamento, vai ser gerado um valor aleatório e ele vai ser guardado na sessão de usuário. Então, aqui a gente já inicia a sessão e já guarda esse valor nessa sessão.

**[01:39]** Beleza. Aí, com esse valor aleatório, ele vai ser passado no endereço do Kikloke. Do Kikloke. É um parâmetro que vai ser reconhecido pelo Kikloke. Esse nonce é passado com esse mesmo nome. A gente passa aqui, por exemplo, um nonce 123. Aí, quando o Kikloke retornar aqui para a gente, no callback, no callback. Beleza.

**[02:24]** Peguei o code e eu vou fazer a troca. Aí, quando a gente for fazer essa chamadinha aqui, vai ser retornado o quê? O access token, a edit token, o fresh token. Então, dentro do payload, nós vamos ter uma nova informação, que é esse nonce. Ele vai estar ali junto com o nome de usuário e tal, as outras informações. A gente tem esse nonce lá, esse nonce que foi passado aqui no endereço de login. Então, eu que iniciei a sessão, eu como usuário, iniciei ali a sessão, meu nonce é 123, eu peguei esse token.

**[03:18]** Na verdade, eu posso consultar, eu posso verificar esse nonce, tanto no access token, quanto no edit token, quanto no refresh token. Eu vou verificar se o nonce que está no payload dos tokens é igual ao nonce que foi iniciado no meu processo de login. Se eu verificar que não é igual, significa que alguém fez um ataque de replay, ou que ela está tentando fazer uma interceptação. Porque essa pessoa, na máquina dela, quando ela acessar aqui o processo de login, vai ser gerado um nonce diferente para ela. Eu, como vítima, vai ser gerado um nonce diferente para mim.

**[04:06]** Então, se ele tentar fazer o replay, não vai dar certo, porque o nonce dele ou não existe, ou existe e é diferente do token que foi gerado ali para a minha máquina, justamente por conta que a gente iniciou dessa forma. Convém falar também que esse nonce, ele pode ser implementado ali no single-page application, nas suas aplicações front-end. Ele ajuda também para não ter esse ataque de replay, mas nós precisamos ficar atentos que no ambiente HTML, tem a total exposição desse processo de autenticação, que isso aqui aconteceria dentro do JavaScript que está rodando no browser.

**[05:00]** Essa proteção não é totalmente efetiva, porque como se tem acesso ali, o atacante pode injetar algum código para que o nonce... Olha o nível de coisa que pode acontecer. O nonce pode ser fixo lá no seu SPA, coloca lá alguma coisa que o nonce é fixo, ou ele consegue fazer a modificação do nonce. Então, quando gerar ali o callback com o code, ele sabe qual é o nonce, então não adianta nada. Então, tem que ficar alerta que essa estratégia de proteção, ela funciona muito bem para replay ataque, onde nós não temos um client totalmente público.

**[05:49]** Ele tem que terminar aqui o processo do lado servidor. Show de bola. Agora, com a gente sabendo isso aqui, na próxima aula nós vamos implementar e ver na prática toda essa proteção acontecendo, pessoal. Então, é isso aí e até a próxima.

---

← [Replay attack](../m07-ataques-no-authorization-code/f328-m07-a02-replay-attack.md) · [Implementacao do nonce](../m07-ataques-no-authorization-code/f328-m07-a04-implementacao-do-nonce.md) →
