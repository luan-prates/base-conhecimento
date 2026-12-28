---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Fluxo de auth - Implicit Flow"
aula: 6
titulo: "Implementando callback da autenticação"
duracao: "14:00"
status: transcrita
conteudo_id: 11013
video_id: "ff06df64-3aaa-4f9b-b6b3-dbfb41cc69cf"
temas: []
---

# Implementando callback da autenticação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Fluxo de auth - Implicit Flow](f328-m08-fluxo-de-auth-implicit-flow.md)

← [Testando autenticação e retorno do callback](../m08-fluxo-de-auth-implicit-flow/f328-m08-a05-testando-autenticacao-e-retorno-do-callback.md) · [Implementação do Context API de Auth - parte 1](../m08-fluxo-de-auth-implicit-flow/f328-m08-a07-implementacao-do-context-api-de-auth-parte-1.md) →

## Transcrição

**[00:00]** Salve, Daz, beleza? Continua a nossa saga no Kikloke. Agora, nós vamos implementar aquele processo do callback que o Kikloke vai redirecionar para a gente, mas nós não vamos ainda terminar totalmente o processo no React. Então, aqui dentro do arquivo utils, eu tenho a lógica independente de React você poder implementar em qualquer outro front-end SPA que você tenha, ou qualquer outro front-end que não seja um SPA também. Então, nós vamos ter uma função de login, nós vamos precisar de três parâmetros, o accessToken, idToken e o stateParam. A lógica aqui é bem parecida com o que a gente fez lá no Express.

**[00:48]** Então, primeira coisa, peguei o state, verifiquei se o state é igual ao state que eu tinha no meu cookie, porque quando eu fiz a geração do endereço de login que redirecionou lá para o Kikloke, nós chamamos o makeLogin. Então, foi estabelecido o valor do stateParam. Então, se o valor é diferente, se retorna um erro. A gente faz alguma coisa para não continuar o processo. Beleza. Agora, uma vez que isso está ok, nós vamos fazer a verificação dos dois tokens. Eu posso receber aqui dois tokens inválidos. Então, essa funçãozinha decodeJWT, ela está utilizando aqui da biblioteca que eu vou colocar aqui em cima, que é o Roce.

**[01:44]** Eu não estou utilizando o JSON Web Tokens, porque o JSON Web Tokens funciona lá no ambiente do Node, e aqui a gente está no front-end. Então, essa lib... Aqui, Roce, é uma nomenclatura para tokens também, não é algo arbitrário. Então, vamos fazer a instalação dela aqui. Eu vou até pegar um install que eu tinha feito antes aqui. Então, aqui vai ser o Roce. O save não precisa. Ele vai instalar ali, beleza. Eu acho que ele vai... Que a tipagem do TypeScript... Acho que não está separado.

**[02:31]** Então, temos aqui, na verdade, o decodeJWT. Na verdade, não é um import default. Está importando apenas uma função. Está sendo reconhecido ali e tudo mais. Então, que se faça um valor inválido, ele vai lançar um erro também. A gente lança uma exceção ali de token inválido. Aí, resta fazer aquela verificação do nonce. Então, eu quero verificar se o nonce no access token é o mesmo que estava no meu cookie, e também se o nonce que está no ID token é o mesmo que está no meu cookie. Caso contrário, eu vou ter que verificar. Caso contrário, inválido nonce.

**[03:18]** Passou tudo isso aqui? Beleza. Então, a gente tem aqui o mínimo feito para poder garantir que está autenticado. Então, eu coloco ali o access token no cookie e a mesma coisa para o ID token. Se eu não precisar de ID token, não precisa colocar e a gente nem precisaria de ter esse parâmetro que eu estou colocando apenas para a gente poder formalizar essa nossa autenticação. E aí, de praxe, estou retornando aqui o token decodificado, que é o decode JWT, ele vai pegar lá o segundo pedaço do token, que é o payload. Tem todas as informações. Então, se eu já precisar utilizar, beleza. Então, está aqui a nossa função. No callback, nós vamos fazer a seguinte questão.

**[04:04]** O callback vai ser montado e a gente vai precisar extrair essa lógica aqui do hash que eu tenho ali, por exemplo, 3.000 com o state. Aí começa, tem o hashtag, tem o state, etc. Logo de cara, aqui seria muito ruim a gente tentar fazer alguma coisa, porque, às vezes, esse hash pode não vir logo de cara. Ele pode vir na segunda renderização do componente. Então, aqui eu vou retornar um loading, por isso que é bom ter um loading para esse tipo de situação.

**[04:54]** A gente vai precisar de loading várias vezes a nossa aplicação para poder fazer o carregamento aqui. Então, eu vou utilizar o useEffect para poder lidar com o meu hash. Então, eu passo aqui, que toda vez que esse hash mudar, nós vamos fazer alguma coisa. Aqui vai ter o caso também, se eu tiver auto-indicado e tentar acessar o callback, então, já poderei redirecionar para o admin, mas eu não vou fazer isso nessa aula ainda. Aí, como a gente vai ter aqui esse hash que vai começar? O valor vai ser, justamente, da hashtag para frente. Se eu passar esse valor para um URLSearchPatterns, sem o hash, eu consigo extrair os valores dali facilmente.

**[05:50]** Então, a gente vai pegar aqui o hash, replace, faço o replace do hashtag por vazio, e passo para esse cara. Então, eu tenho o SearchPatterns, eu consigo extrair as informações que eu preciso. O que eu quero extrair? Access token, id token, e quase que ele fechou, e o state. Beleza. Então, aqui eu já posso fazer a verificação, porque se esses valores não existirem, esse get aqui vai tentar pegar o valor. Se o valor não existir ali, eu posso ter um monte de parâmetros, ele retorna nulo.

**[06:38]** Então, logo aqui de cara, se eu não tenho algum desses três, então, sim, eu não tenho o access token, ou se eu não tenho id token, ou se eu não tenho o state, então, aqui eu poderia navegar, depois a gente faz esse ajuste de navegar para o login novamente, porque aí nós mandamos para a página de login, que vai redirecionar de volta para o QCloak. Mas, beleza, passou desse if, então, chama aquele login lá do útil, passando o access token, o id token, e o state pattern. Ele está falando aqui que eu não posso passar, porque tem possibilidade de ser nulo.

**[07:30]** Na verdade, aqui eu já passei esse if, ele não deveria mostrar isso. String ou nulo. Aqui a gente pode colocar o assertion nulo do TypeScript, para forçar assim, olha, ou poderia, na verdade, o assertion nulo não é o melhor caso. Se eu forçar aqui a conversão para string, então, ele não vai chamar. Então, aqui, pronto, eu fiz o login, ou seja, eu estou colocando os dois tokens nos meus cookies. Após fazer isso aqui, eu posso fazer o redirect lá para o...

**[08:19]** Poderia fazer o redirect para o próprio login, porque ele faz lá para o admin. O callback aqui poderia ficar livre de saber para onde que tem que redirecionar no final das contas. Então, por enquanto, vamos deixar aqui um console.log. Deu certo. E a gente olha o cookie para ver se está lá com as duas informações. Beleza. Agora, vamos fazer aqui o seguinte. Acho que eu estou com tudo rodando ali e não vai dar zico, vai. Na verdade, eu não estou com tudo rodando, não. Porque a minha aplicação não estava rodando.

**[09:05]** Então, vamos lá. Recarregando aqui, beleza. User, arroba user.com, mais a senha. Beleza. Olha, mostrou duas vezes, deu certo, né? Então, essa questão das múltiplas renderizações ali, elas podem acontecer e, no caso, um detalhe importante quando você está desenvolvendo com React e no arquivo principal ou trailindex.tsx ou main.tsx, quando tem ali o strict node envolvendo o componente root, vai fazer com que ele force uma renderização novamente porque aí ele fica analisando ali coisas que você pode ter errado, inclusive até no useEffect, dependências que não estão aqui como array de dependências, por exemplo.

**[10:01]** A gente tem aqui o slint que poderia mostrar uma série de coisas, então, ele faz essa força novamente. Foi por isso exatamente que aconteceu mais de uma renderização. Mas, no final das contas aqui, a gente colocando dentro do useEffect é mais conveniente para deixar um loading, porque isso aqui pode ter um tempo de processamento e etc. Então, vai mostrando ali em quanto aqui acontece e redireciona de volta. Se dá uma comunicação mais assertiva para o usuário, ele não fica com a tela esperando o que vai acontecer se eu colocasse ele direto, né? Aquela mesma situação lá do login. Daria para poder fazer um engancho ali e fazer o redirecionamento, mas é bom que a gente melhore essa comunicação.

**[10:53]** Então, estou deixando essas dicas também no meio do projeto. Agora, a gente confirma se tudo aconteceu ao olhar aqui os cookies. Então, olha só, a gente tem o state e o nonce que estão armazenados. E o editToken e o accessToken, que são todos os dois tokens JWT. Então, isso aqui garante que eu estou autenticado. É assim que a gente vai se pautar. Lembrando que eu já falei aqui também nesse capítulo de implicit node, quando eu trabalho, eu poderia estar implementando o authorization code do front-end, espero que isso tenha ficado claro, que é muito mais seguro. A gente viu desvantagens e desvantagens, mas eu poderia ter várias análises para ver se eu estou autenticado ou não.

**[11:40]** Ter apenas no cookie não seria somente a forma de fazer. Verifico se o token está válido, poderia verificar outras informações também, inclusive até validar o token. A gente não viu aqui ainda no curso, mas tem uma rota do cookie cloak, que é barra realms, barra o cycle. Eu não lembro o nome, eu sempre esqueço. Vou pedir para o Copilot gerar aqui para mim, justamente esse endereço aqui, tem o well-known OpenID configuration.

**[12:28]** A gente conseguiria extrair esse endereço público para todo o realm que a gente tem, mas não tem alpha aqui, ele colocou alpha, não tem. Aqui nós temos todo o manifesto do servidor OpenID Connect e tem aqui o JKWKS, que é justamente esse endereço aqui, que são os certificados do nosso servidor. Aqui eu tenho os certificados públicos, que quando a gente trabalha com a chave de validação do JWT, não vai ser apenas um hash, vai ser um certificado privado que eu consigo emitir os tokens e o público. Eu conseguiria até mesmo sem ter que colocar diretamente ali na aplicação a hardcoded, eu conseguiria acessar esse endereço e puxar esse certificado ou já poderia colocar lá, enfim.

**[13:23]** A gente poderia ter várias verificações, mas essa aqui que a gente está fazendo é a mais básica, mas a gente tem que estar ciente de entender o contexto e saber se seria interessante acrescentar outras verificações. Uma vez que eu tenho aqui o token armazenado, se esse token não for válido também, se for alguém injetando alguma coisa aqui, quando bater na nossa API não vai funcionar, porque o token não foi emitido pelo QCLO, que foi gerado pelo atacante. Maravilha, pessoal. Vamos continuar na nossa saga. É isso aí e até a próxima.

---

← [Testando autenticação e retorno do callback](../m08-fluxo-de-auth-implicit-flow/f328-m08-a05-testando-autenticacao-e-retorno-do-callback.md) · [Implementação do Context API de Auth - parte 1](../m08-fluxo-de-auth-implicit-flow/f328-m08-a07-implementacao-do-context-api-de-auth-parte-1.md) →
