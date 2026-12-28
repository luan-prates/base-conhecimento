---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "JWT em clientes frontend"
aula: 6
titulo: "Vantagens e desvantagens ao usar localstorage"
duracao: "05:50"
status: transcrita
conteudo_id: 15736
video_id: "d4f8ecb9-c391-4e0c-b496-be5ea56bd262"
temas: []
---

# Vantagens e desvantagens ao usar localstorage

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [JWT em clientes frontend](f428-m06-jwt-em-clientes-frontend.md)

← [Local storage - logout](../m06-jwt-em-clientes-frontend/f428-m06-a05-local-storage-logout.md) · [Explicação sobre as opções de criação de cookies](../m06-jwt-em-clientes-frontend/f428-m06-a07-explicacao-sobre-as-opcoes-de-criacao-de-cookies.md) →

## Transcrição

**[00:00]** Agora que nós terminamos o arco com o Local Storage, chegou uma aula muito importante. Falar se armazenamento com o Local Storage é errado ou não é. E, a princípio, não tem nada de errado. A gente vem falando aqui que a autenticação tem a ver com os riscos que você quer correr. Uma coisa é eu estar, às vezes, em uma aplicação que é uma plataforma como o Google e eu estar em uma aplicação menor. Não é nenhum demérito, mas a questão é que, em uma plataforma como o Google, vão ter que ter muito mais políticas e muito mais preocupações que a maioria das outras aplicações não vão ter. Então, tudo é questão de risco.

**[00:50]** Porque se acontecer uma invasão ou uma captura de credenciais no Google, isso vai custar muito caro para eles. Agora, dependendo da sua aplicação, não. Então, é risco. Por que se fala que local storage é um armazenamento incorreto ou errado? Exatamente por conta de um motivo. Vamos lá. Vamos aproveitar aqui para poder fazer um novo login. Eu acho que eu não estou rodando a minha API aqui. Vou fazer a execução dela. E que até aproveitando o ensejo, a diferença do local storage para o session storage, que no session storage eles não compartilham, cada guia aqui tem o seu session storage, local storage é compartilhado entre as duas, então pode usar o sessionStorage também para poder fazer armazenamento, então a pessoa poderia logar em duas contas diferentes nas duas abas. A diferença tudo. Então, quando eu tenho essa acessibilidade, nós temos um ataque muito comum que acontece em browsers todos os dias, que é o XSS, que a gente vai ver depois.

**[02:26]** Eu não quero falar disso nessa aula. Mas é um ataque que vai se injetar código, pode vir pela URL, pode, às vezes, alguém ter cadastrado alguma coisa no banco de dados que volta aqui, mas é um ataque que vai se aproveitar de execução de JavaScript aqui na página que você está. E se eu estou executando JavaScript, eu posso simplesmente fazer o quê? Eu posso acessar o local storage, get item, pegar o que eu preciso, e depois fazer um fat para algum lugar para eu poder enviar essas credenciais para mim e eu poder acessar. Esse é o primeiro problema. Então, a questão é você tem testes na sua aplicação, você confia ela está 100% segura?

**[03:19]** A pergunta, 100% segura que nós não conseguimos injetar JavaScript malicioso nela? Às vezes você está desenvolvendo a sua aplicação e você tem essa determinada confiança. Mas aí que está o ponto de um single page application, porque quando a gente acaba gerando aqui a versão de produção, vai acabar gerando um bundle JavaScript aqui bem grande com emaranhado de bibliotecas. Vai ter o Vue, pode ter o Axios, pode ter um monte de outras bibliotecas, e às vezes a biblioteca mais inofensiva que você achar que ela não tem... Ah, eu estou usando aqui uma biblioteca besta para poder fazer alguma coisa na minha aplicação. Pode ser essa biblioteca que pode estar permitindo essa vulnerabilidade.

**[04:11]** Então, o ponto aqui do browser, a gente tem basicamente duas formas de trabalhar. Isso também acontece com cookies que não são HTTP only, que a gente vai ver depois. No caso do cookie, a gente acessa direto dessa forma aqui. Se eu fizer um cookie convencional, sem HTTP only ou local storage, eu estou suscetível a esses ataques. Se injetar código, consegue pegar as credenciais. Então, se fala que local storage é errado, porque se torna mais simples de você capturar essas credenciais. É por isso que se acaba recomendando cookie HTTP only, mas não significa que seja uma verdade para todas as aplicações.

**[05:07]** Então você tem que saber lidar com o seu risco e entender as vantagens e desvantagens. Com o local storage, sempre para poder fazer todas as chamadas, eu tenho que chegar lá no meu local storage, pegar as credenciais e enviar eu mesmo. Igual está acontecendo aqui. Tanto para poder fazer o acesso API, para poder fazer o refresh token. Tá, então, você pode, às vezes, ver a aplicação que armazenou local storage, mas essa aplicação está se preocupando com esse ataque, ela está mitigando ou não existe esse tipo de ataque, não tem problema nenhum acessar com local storage, tá? Então, essa aqui é a primeira lição que a gente tem de como lidar com essa autenticação do lado front-end.

---

← [Local storage - logout](../m06-jwt-em-clientes-frontend/f428-m06-a05-local-storage-logout.md) · [Explicação sobre as opções de criação de cookies](../m06-jwt-em-clientes-frontend/f428-m06-a07-explicacao-sobre-as-opcoes-de-criacao-de-cookies.md) →
