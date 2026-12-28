---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Portal do usuário - Codeflix - React.js (Front-end)"
modulo: "Introdução"
aula: 3
titulo: "Projeto Inicial"
duracao: "14:45"
status: transcrita
conteudo_id: 11181
video_id: "6230f409-015c-47d7-9f17-9e9c2b65e04f"
temas: []
---

# Projeto Inicial

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Portal do usuário - Codeflix - React.js (Front-end)](../f331-portal-do-usuario-codeflix-react-js-front-end.md) › [Introdução](f331-m01-introducao.md)

← [Código-fonte](../m01-introducao/f331-m01-a02-codigo-fonte.md) · [Prettier Config](../m01-introducao/f331-m01-a04-prettier-config.md) →

## Transcrição

**[00:00]** Fala pessoal, como é que vocês estão? Espero que vocês estejam muito bem, eu estou muito bem, seja muito bem-vindo, seja muito bem-vinda a mais uma das nossas aulas. Galera, então a gente vai dar continuidade a nossa parte introdutória aqui do código do CodeFlix agora voltado mais para o front-end. E uma das coisas que eu queria conversar com a gente nessa aula é pra gente realmente já começar a contar na porta ali, falando de código. E o objetivo dessa aula é a gente setar o nosso repositório inicial já deixando mais ou menos configurado da forma que a gente vai utilizar ele. Então a gente vai pegar todas aquelas ferramentas que nós falamos na aula inicial e nós já vamos deixá-las setadas no projeto, pelo menos boa parte delas, pra que daí a gente consiga já fazer cada aula, a gente tenha um deploy e a gente faça a parte de teste.

**[00:49]** Então vem aqui comigo que a gente vai dar uma revisada super rápida aqui no que a gente falou na aula passada e depois a gente vai dar continuidade já criando o projeto, já deixando ali a base pronta pra gente trabalhar junto. Então, olha só, isso aqui foi o que a gente começou na última aula, onde a gente vai criar uma aplicação com o Next.js e basicamente são essas as vantagens de usar o Next.js. A gente tem bastante coisa que nós vamos explicar passo a passo. Então, não só isso, a gente vai estar utilizando o Twinwind, a gente vai estar utilizando o Keycloak pra autenticação, mas de uma forma que a gente pode, lá na frente, na verdade, plugar qualquer outro esquema de autenticação. Então a gente tem, por exemplo, o NextAuth, que também é uma opção válida.

**[01:35]** E pra testes a gente vai usar o JSONWebServer pra fazer a questão do mock das APIs e a gente tem um desenvolvimento offline também um pouco mais interessante. Pensando muito no feedback que a gente recebeu de vocês, então muito obrigado por isso, pra tornar as aplicações mais fáceis de se conversar, tá bom? Então, olha só, a primeira coisa que a gente vai estar fazendo é... eu vou ter aqui esse pacote chamado create-next-app e esse pacote a gente já pode usar ele diretamente, vai ser basicamente a aplicação que a gente vai utilizar semelhante ao create-react-app pra dar start, pra fazer o bootstrap do nosso projeto.

**[02:21]** Como vocês podem ver, o projeto tem bastante engajamento aqui, então a gente tem mais de 100 mil downloads mensais, a gente está na versão 13.4.7 e com isso a gente tem acesso a exatamente os exemplos oficiais do Next.js como template, então eu recomendo demais esse pacote pra gente iniciar com ele porque torna esse processo de criação da aplicação inicial muito simples. E aqui a gente pode ver que ele tem alguns parâmetros que a gente pode estar utilizando, a gente seta aqui o diretório do projeto, a gente pode passar opções como TypeScript, como usar ou não o npm, se a gente quer puxar algum exemplo, algum template de exemplo e algum path.

**[03:08]** Então, o importante é que a gente pode utilizar ele com o npmx e daí a gente já faz o scaffold do nosso projeto completo. E com isso ele vai ajudar a gente também a definir, setar e configurar já o Twinge e o ISLint. Então vamos lá, sem mais delongas, eu vou abrir aqui meu terminal. Opa! Perfeito! Deixa eu até aproveitar para atualizar aqui. E dado que eu já tenho esse pacote instalado, o que a gente vai fazer? Aqui no meu desktop, você pode escolher qual destino que você se sente melhor.

**[03:58]** Eu vou utilizar o comando npmx e aí a gente vai utilizar create-next-cap. E aí, essa CLI, a primeira coisa que ela vai nos perguntar qual é o nome do projeto. E aí a gente vai chamar de CodeFlixFrontEnd ou CodeFlixClient. Ele vai perguntar se a gente quer utilizar TypeScript para esse projeto. A resposta é sim, a gente vai utilizar bastante TypeScript. A gente já vai deixar configurado também basicamente o ISLint. Ele vai perguntar se a gente quer ou não utilizar Twinge CSS. A gente vai utilizar Twinge também. E a gente vai utilizar como base o src, como diretório base da aplicação.

**[04:47]** Sim, a gente vai utilizar uma feature que é experimental, que na verdade agora já está bem adaptado, na verdade nem é tão mais experimental assim, que é o AppDirector no Next.js. E a gente vai utilizar ele também. E a gente vai utilizar aqui o import alias também configurado padrão. Basicamente, esse projeto já deixa aqui para a gente setado um alias também na hora da gente fazer os importes, que deixa o código bem mais bonito. Então, dito isso, vamos esperar aqui completar. Perfeito. Ele vai instalar as dependências para a gente. Então, a partir do momento que as dependências estiverem instaladas, a gente vai ter o nosso projeto ali rodando.

**[05:33]** E aí, o que eu posso fazer? Eu posso vir aqui e vir em CodeFlixClient. Então, ele está aqui já. A gente pode dar um yarn aqui para ele instalar as dependências. E aí, depois de instalar as dependências, enquanto ele está instalando, na verdade, vai ser rápido, a gente pode abrir aqui o nosso VS Code para ver como é que o projeto vai estar organizado inicialmente, tá bom? Então, belezinha, ele instalou tudo certo aqui. Vou dar um yarn dev para ele já iniciar um servidor aqui na minha porta 3000. Enquanto isso, vamos dar uma olhada no que foi criado, tá? Então, ele criou para a gente aqui uma pasta do Next.js, já tudo configuradinho.

**[06:21]** A gente tem a nossa pasta src usando o AppDirector, que é uma feature do Next.13 que a gente vai falar. Basicamente, é o esquema como a aplicação agora vai ser dividida. Se você vem do Rails e de frameworks parecidos, você vai sentir muito em casa, porque essa é uma funcionalidade bem bacana. A gente tem layout, tem páginas, e cada diretório funciona ali como se fosse um divisor para partes da nossa aplicação. Então, cada diretório vai ter também uma página, que pode ter um API e também pode ter um layout. Aqui a gente tem os nossos arquivos de configuração. Então, aqui, olha, a gente tem dentro do... A gente tem o ESLint.json, a gente tem o nosso gitignore, a gente tem o nextconfig, já coloca na variável aqui do next, experimental, e a gente tem configurações já do Tailwind para post.css e configurações aqui do próprio Tailwind já setadas para a gente para tomar em consideração o TypeScript e o JSX.

**[07:19]** Não só isso, a gente também tem toda a nossa configuração inicial do TypeScript em si, com o target, com os cheques iniciais, e onde ele vai ser incluído, no caso aqui, tudo que for .typescript, .tsx e next.types. O resultado disso é que se a gente vier agora aqui na porta localhost 3000, nós vamos ter a nossa aplicação, o nosso next, ele está rodando aqui. Então, essa é a página inicial. E uma das coisas legais, como eu comentei para vocês, é que a gente já tem basicamente tudo instalado aqui, pronto para começar. Então, olha só que legal, a gente vai falar um pouco mais sobre isso, mas aqui no meu Tailwind config, a gente consegue estender, a gente consegue criar arquivos de configuração, que a gente vai entrar em mais detalhes nas outras aulas, mas basicamente, se eu vir aqui agora dentro da minha página, que é a página inicial, e modificar alguma coisa, a gente já tem o hot reload já programado, então, assim que eu salvar, se eu visitar a minha página, ele já atualizou e a gente tem acesso aqui a todas as classes do Tailwind.

**[08:29]** Então, olha só, se eu vir aqui, a minha página vai aparecer sem conteúdo nenhum. Por enquanto, a gente vai deixar o conteúdo padrão do next, tá bom? A gente não vai mexer nada nessa página inicial, porque uma das coisas que eu quero fazer com vocês agora é ir pelo processo de build. Então, vamos fazer o seguinte, olha só. A primeira coisa que eu vou fazer aqui, deixa eu abrir aqui de novo o VS Code, a primeira coisa que a gente vai fazer juntos é, aqui no meu package.js, a gente tem os nossos comandos de fazer o build, dar o start, dar o link, então eu vou fazer primeiro aqui o build, inicialmente, pra gente ter uma informaçãozinha de como é que vai estar sendo coletado, né?

**[09:21]** Como é que a nossa aplicação vai estar funcionando. Então, ele vai gerar as páginas estáticas. Notem que uma das vantagens do next é justamente como ele, se eu vier aqui agora, dentro das minhas pastas, a gente vai ver que eu tenho toda a parte da aplicação aqui sendo gerada e eu tenho tudo isso gerado de forma estática. Então, o que vai ser gerado de JavaScript em si, ele vai ser super otimizado. Então, aqui a gente vê que, olha, tem até um API rodando e o JavaScript que é enviado pro cliente aqui tá zero e pra primeira página a gente tem alguns bytes apenas aqui sendo enviados. Não só isso, eu quero que a gente utilize agora a VSL, a plataforma em si, pra gente fazer o deploy dessa nossa aplicação.

**[10:12]** Então, outra coisa que vai ser diferente é que a gente vai estar trabalhando sempre com deploy a todo instante. Então, uma das primeiras coisas que a gente tem que fazer, a primeira coisa que eu vou fazer aqui, a gente vai adicionar isso no repositório no GitHub. Então, eu tenho esse repositório aqui, eu vou fazer o seguinte, eu vou dar um git remove. Então, a gente adicionou uma origem aqui, tá certo? Eu coloquei o meu repositório do GitHub, esse repositório que a gente vai estar referenciando aqui dentro do full cycle, tá? Que é esse fc3-codeflix-frontend. Então, eu vou adicionar todos os arquivos aqui que estão faltando, tá bom?

**[11:01]** Vou dar um publish aqui, pra gente sincronizar. Então, a gente vai adicionar todos os arquivos aqui, tá bom? Então, eu vou adicionar todos os arquivos aqui, pra gente sincronizar. Até mais!

---

← [Código-fonte](../m01-introducao/f331-m01-a02-codigo-fonte.md) · [Prettier Config](../m01-introducao/f331-m01-a04-prettier-config.md) →
