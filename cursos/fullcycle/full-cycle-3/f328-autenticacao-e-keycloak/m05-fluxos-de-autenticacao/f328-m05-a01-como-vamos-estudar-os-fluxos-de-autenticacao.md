---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Fluxos de autenticação"
aula: 1
titulo: "Como vamos estudar os fluxos de autenticação"
duracao: "05:49"
status: transcrita
conteudo_id: 10936
video_id: "4cace7bc-9d9c-4803-ba5d-c6211413eccb"
temas: []
---

# Como vamos estudar os fluxos de autenticação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Fluxos de autenticação](f328-m05-fluxos-de-autenticacao.md)

← [Gerando um-id_token](../m04-id-e-access-token/f328-m04-a03-gerando-um-id-token.md) · [Criando base do projeto Node para montar os fluxos](../m05-fluxos-de-autenticacao/f328-m05-a02-criando-base-do-projeto-node-para-montar-os-fluxos.md) →

## Transcrição

**[00:00]** Salve, Deus, beleza? Continuamos a saga aqui no Kikloke. Agora nós viramos de chave aqui no curso. Vai ser um capítulo bem legal, porque nós vamos trabalhar com os fluxos de autenticação. Então, a ideia aqui nesse capítulo é que a gente veja as várias formas diferentes de autenticar aplicações. E por que isso é importante? Porque os fluxos de autenticação, eles são adequados a determinadas situações. Então, vamos supor que eu tenha lá uma aplicação convencional, com um servidor, com back-end, etc., na minha linguagem de programação. Então, tem um fluxo de autenticação adequado para essa minha aplicação. Às vezes pode ter até mais de um, dependendo do contexto.

**[00:47]** Ah, eu tenho uma aplicação React lá, SPA, nem feita connect, nem nada, aplicação React convencional, também tem um fluxo de autenticação adequado ali. Então, a gente precisa saber os fluxos de autenticação adequados. A gente vai ver os fundamentos disso. Daqui a pouco eu vou explicar como a gente vai fazer isso aqui nas próximas aulas. Nós vamos entender os fundamentos, porque aí vai ficar muito fácil de você saber o que está acontecendo. Se você está trabalhando com KeyCloak, você precisa saber qual é o fluxo de autenticação. As requisições que estão acontecendo, o que está acontecendo por debaixo dos panos. Porque se você não souber, corre um risco muito grande de ter breches de segurança, de passar algum ponto ali que não está bacana, e a sua autenticação está vulnerável.

**[01:40]** Outro detalhe importante também sobre os fluxos de autenticação é que se você escolher um fluxo inadequado para a sua aplicação, você pode perder uma das principais vantagens de trabalhar com um servidor de identidade específico, que é o Single Sign-On. Que é aquela ideia lá como a gente está utilizando os serviços do Google, quando eu acessei o Gmail, ali numa máquina que eu não tinha acessado antes, o que ele vai fazer? Ele vai me pedir autenticação. Mas eu estou me autenticando no Gmail, necessariamente? Não. Eu estou me autenticando no servidor de identidade, e o Gmail é uma aplicação cliente do servidor de identidade do Google, que vai ver se eu estou autenticado lá. Beleza?

**[02:27]** Eu não preciso me autenticar mais, uma vez feito, se eu acessar o Google Drive, também já estou autenticado, se eu acesso o Google Analytics e AdWords, eu não tenho que me autenticar mais. Então, se você escolheu um fluxo de autenticação inadequado, vai que você queira, às vezes você não quer trabalhar com o Single Sign-On, mas aí a sua ideia é trabalhar com o Single Sign-On. E aí você escolheu o fluxo de autenticação incorreto. Pronto, você perdeu essa facilidade. Isso é muito útil para o usuário, ele se autenticar uma vez só, tendo em vista que você tem várias aplicações diversas. Então, nós vamos trabalhar da seguinte forma aqui no capítulo. Eu quero criar esses fluxos de autenticação, criando aplicações, ou seja, front-end, ou seja, back-end, para deixar bem claro o que está acontecendo.

**[03:20]** Ao trabalhar com esses fluxos, eu não quero trabalhar com nenhuma biblioteca do próprio Key Cloak, porque nós temos algumas bibliotecas que nos ajudam a trabalhar com essa autenticação e também com a autorização. Eu quero criar esse fluxo manualmente e eu vou usar JavaScript barra TypeScript, porque no final das contas, a gente tem que usar alguma linguagem de programação. Eu sei que você está vendo esse curso aqui, você é especialista em Java, ou no C Sharp, ou em Golang, ou PHP, ou Python, ou outra linguagem de programação, as linguagens que normalmente a gente tem em outros módulos no curso. Então, eu não quero que você se preocupe necessariamente com os conceitos da aplicação JavaScript. Você não precisa saber JavaScript, você é especialista em TypeScript e em nada disso, muito menos no Node.js, quando a gente utilizar uma aplicação do lado back-end.

**[04:14]** Preste atenção nos fundamentos, porque o que eu passar no Node.js, da forma que eu passar, vai ser idêntico ao que você vai usar na sua linguagem de programação. Estou fazendo uma requisição HTTP lá no Node.js. Posso usar um set API da vida. Na sua linguagem de programação, você vai usar a biblioteca ou a forma que você quiser lá. Se você souber os fundamentos, se você entender a ideia, que é isso que eu quero que você entenda, você vai conseguir implementar na sua linguagem de programação. Como eu falei lá no início do curso, a gente vai ver a autenticação focada nas linguagens de programação. Até depois, em off, cada fluxo desse que eu vou fazer aqui, que é um fluxo fundamental, eu faço em off e acrescento no projeto em cada linguagem de programação que a gente tem aqui no curso.

**[05:05]** Então, libera a sua cabeça de JavaScript, apesar que JavaScript, TypeScript é a escolha justamente porque é muito fácil de pessoas de outras linguagens de programação entenderem. Então, a ideia vai ser justamente essa. Eu vou criar aqui um projeto Node.js, tudo mais, com TypeScript. Eu quero mostrar esse projeto sendo criado do zero, só para poder ponderar algumas coisas e entender como você vai rodar esse exemplo. Então, é um novo desafio que a gente tem aqui no curso. Agora, trabalhar com esses fluxos de autenticação, você vai sair desses fluxos de autenticação sabendo o que você tem que fazer para poder autenticar as suas aplicações. Então, pessoal, é isso aí e até a próxima.

---

← [Gerando um-id_token](../m04-id-e-access-token/f328-m04-a03-gerando-um-id-token.md) · [Criando base do projeto Node para montar os fluxos](../m05-fluxos-de-autenticacao/f328-m05-a02-criando-base-do-projeto-node-para-montar-os-fluxos.md) →
