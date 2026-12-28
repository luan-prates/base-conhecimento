---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "JWT em clientes frontend"
aula: 5
titulo: "Local storage - logout"
duracao: "03:57"
status: transcrita
conteudo_id: 15735
video_id: "f944f66c-349a-4326-a4ef-400238acb488"
temas: []
---

# Local storage - logout

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [JWT em clientes frontend](f428-m06-jwt-em-clientes-frontend.md)

← [Localstorage - validação e renovação da autenticação](../m06-jwt-em-clientes-frontend/f428-m06-a04-localstorage-validacao-e-renovacao-da-autenticacao.md) · [Vantagens e desvantagens ao usar localstorage](../m06-jwt-em-clientes-frontend/f428-m06-a06-vantagens-e-desvantagens-ao-usar-localstorage.md) →

## Transcrição

**[00:00]** Vamos terminar o logout com o local storage. Eu não dependo de mais nada nesse contexto que eu tenho. Eu tenho que lembrar que eu tenho os tokens JWT, depois a gente vai falar sobre isso, de armazenamento do lado servidor, para poder fazer invalidação. A gente não chegou nessa parte ainda, vai ser na parte de melhores práticas. Por enquanto a gente tem esses tokens sendo gerados, não está sendo armazenado a não ser no browser. Então, o logout é simplesmente fazer um local storage e remove item storage remove item para access token e fresh token. Simples. Porque uma vez que eu removo, eu não tenho essa informação mais, ela vai bater aqui no meu router, e essa lógica aqui que vai...

**[01:16]** Na verdade, nem é aqui. A gente vai fazer a remoção e vai redirecionar para o login. Se eu tentar acessar o barra protected, é ele que está garantindo. Então, na verdade eu precisava do router. Deixa eu deixá-lo aqui em cima. Aí aqui eu copio daqui. Aqui não tem nenhum formato. Pronto.

**[02:03]** Aí eu faço aqui um router. não tem nenhum formato. Pronto. Aí eu faço aqui um router push barra login. Pronto. Então, estou aqui na minha área protegida, faço um logout, olha lá, removeu, voltou para a área de login. Eu não consigo mais acessar a área protegida, né? A não ser que eu faça o login novamente. E a minha API não está rodando. Run dev. Agora sim. Eu estou colocando o logout ali em cima, mas eu já coloquei o link aqui para poder facilitar. Toda a navegação é direto no browser.

**[02:50]** Então, quando eu tenho... aqui já ficou uma lição que você já deve ter percebido. Quando eu tenho armazenamento no local storage, eu tenho muita flexibilidade, na verdade, e mais responsabilidade também, porque eu estou armazenando aqui da forma que eu quero, é só fazer o armazenamento, e eu cuido disso, na criação e também na remoção. Agora, quando eu trabalho com o Qoocs, aí a manipulação é um pouco diferente, mas a questão é que não é errado armazenar no local storage, eu não quero falar disso nessa aula, eu estou caminhando aqui cada degrau para que a gente entenda todo esse processo.

**[03:39]** O que importa não é você entender essas questões do Vue, é entender os conceitos que eu estou passando aqui. São esses conceitos que são essenciais para que de fato você consiga construir uma boa autenticação no seu front-end.

---

← [Localstorage - validação e renovação da autenticação](../m06-jwt-em-clientes-frontend/f428-m06-a04-localstorage-validacao-e-renovacao-da-autenticacao.md) · [Vantagens e desvantagens ao usar localstorage](../m06-jwt-em-clientes-frontend/f428-m06-a06-vantagens-e-desvantagens-ao-usar-localstorage.md) →
