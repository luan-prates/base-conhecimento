---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Sistema de migração com Sequelize"
aula: 2
titulo: "Criando commando para gerenciar as migrações"
duracao: "08:40"
status: transcrita
conteudo_id: 11800
video_id: "8d7d39e1-5db5-450b-b85b-3457db62b777"
temas: []
---

# Criando commando para gerenciar as migrações

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Sistema de migração com Sequelize](f344-m13-sistema-de-migracao-com-sequelize.md)

← [Criando instância do Umzug](../m13-sistema-de-migracao-com-sequelize/f344-m13-a01-criando-instancia-do-umzug.md) · [Criando migração para a tabela de categorias](../m13-sistema-de-migracao-com-sequelize/f344-m13-a03-criando-migracao-para-a-tabela-de-categorias.md) →

## Transcrição

**[00:00]** Salve, beleza? Continuamos a nossa saga aqui no nosso CodeFix, nós admindo o catálogo. Na última aula, nós utilizamos o OnZug, que é uma lib produzida lá pelo próprio pessoal que mantém o SQLite para poder trabalhar com o sistema de migração. E nós geramos ali uma função que devolve a instância do OnZug. E aquele OnZug, ele já tem um command line envolvido. A gente nem usou na aula passada, mas a gente vai fazer nessa aula. Então, vamos para o nosso VS Code. Agora, que eu já tenho essa instância aqui, toda vez que eu quiser fazer uma... A gente poderia até usar o test node para poder executar de brincadeira aqui. Então, se eu passar uma instância do SQLite, eu posso rodar como um CLI e ele vai habilitar ali uma série de opções para a gente poder trabalhar.

**[00:53]** Mas a gente vai fazer uma integração com o Nest, porque a gente tem ali o nosso framework e tudo mais. Então, convém a gente já, nessa aula, deixar tudo pronto aqui com a nossa aplicação do Nest. Como nós temos um database module, dá para a gente poder criar um módulo ali. Se eu fizer... entrar aqui, eu posso fazer um nest-generate-module chamado de migrations. Vamos ver como ele vai criar isso aqui. Eu vou passar ele para a raiz.

**[01:38]** Ele atualizou o database module. Eu não quero que ele faça... Ele vai ser um módulo independente, então, tira essa partezinha daqui. Tem que voltar ao estado original. Então, tem um módulo aqui para poder trabalhar com as migrações. Por que eu estou criando um módulo separado? Porque esse módulo aqui vai iniciar somente a parte de banco de dados. Iniciar somente a parte de banco de dados para a gente poder rodar somente a questão de migrações. Então, aqui nesse módulo, nós vamos ter um imports. E aí, nós vamos usar aquele config module, o nosso, for-routing, e depois o database module.

**[02:34]** Somente isso. Aí, agora, vamos pegar aqui, na raiz da nossa aplicação, nós vamos criar um migrate, que vai ser igual ao main, mas o propósito vai ser somente rodar as migrações. Então, eu vou colar o mesmo código aqui. Aí, nós vamos criar uma aplicação. E aqui eu não vou usar o create convencional, porque ele é usado ali para a gente poder iniciar a aplicação HTTP e tal. Aqui, a gente vai usar o create application context, quando você quer criar uma aplicação para você definir como você vai rodar as coisas.

**[03:21]** Então, aqui eu passo o meu módulo de migração. Para ele não ficar mostrando toda hora que a gente executar isso aqui e todos os logs verdinhos lá do nest, eu vou colocar aqui um logger error. Isso aqui vai fazer com que o nest somente mostre, somente que log erro, se não log warnings e outras coisas. Isso aqui também não precisa. Aí, aqui, agora, eu consigo pegar a instância do SQLite. Então, const SQLite, app, get, get connection token. E aqui que vem o segredo.

**[04:07]** Eu vou usar aquele migrator lá do core que a gente criou na aula passada, passando a instância do SQLite, fazendo um run as CLI. Pronto. E aqui vem o bootstrapping. Então, aqui está uma outra forma de a gente lidar com a nossa aplicação. Tá. Aí, para poder ficar fácil a execução disso aqui, nós vamos criar aqui embaixo. Inclusive, está tudo ordenadinho aqui por ordem alfabética. Então, depois do L vem o M. Vou colocar um migrate. Então, aqui nós vamos rodar um node menos R, passando um tsnode register. Eu só quero que ele faça a transpilação puxando o arquivo migrate.ts, por exemplo.

**[05:02]** Aqui eu estou executando ele direto de um ts. Se eu quisesse executar ele no modo... Inclusive, a gente pode até colocar um .ts e um migrate.js, que é somente chamando o arquivo. No caso desse aqui, eu não precisaria ficar compilando lá, mandando para dist o arquivo. Tá. Agora, vamos fazer aqui a nossa execução, então. Ele vai pegar o nosso envio por padrão, como ficou light em memória, até bom.

**[05:49]** Então, vamos voltar aqui para a raiz, fazer o npm migrate.ts. Aí, ele está cheando aqui por conta do joy. Se eu esqueci de fazer alguma coisa, que eu coloquei menos R, tsnode register transpiler only, apontando. E aqui eu tenho o S... Vou colocar uma expressão aqui, que é o Smodule interoperability.

**[06:37]** Para ver se o joy não dá zika aqui na hora de... Agora sim. Inclusive, vamos fazer uma coisa aqui, que é rodar os testes por padrão. A gente mudou ali uma configuração de TypeScript. Tem que ver se os módulos não estão quebrados. Vou rodar tudo aqui. Foi de bola. Eu tenho que rodar também os testes. E2E, né? Então, vamos rodar aqui em band. Isso não quebrou nada. Essa é a opção que a gente habilitou aqui do TypeScript. Serve para que ele... Normalize a importação de módulos como um JS.

**[07:22]** Quando a gente executou direto aqui com o tsnode, ele não conseguiu importar corretamente o joy lá, que a gente tinha usado para validação. Então, aquilo ali normaliza. Agora, a gente já viu aqui o resultado. Tem um command-line bem bacana aqui. Migrate-ts. Então, eu posso fazer um up, que é executar migrações que não foram executadas ainda, fazer uma reversão de uma migração já executada, listar migrações pendentes e executar... Na verdade, mostrar a lista de migrações que foram executadas e criar uma nova migração. Então, eu fiz isso aqui com o nest, mas se eu quisesse criar apenas um ts ali, chamando aquele migrator que nós criamos aqui, desde que eu passasse a instância da conexão com o SQLite e tudo certinho, beleza.

**[08:22]** Mas aí a gente já fez com o próprio nest. Maravilha, pessoal. Na próxima aula, a gente cria aqui a migração e termina esse processo aí para deixar já a migração da tabela de categoria pronta. Então, vamos evoluir a nossa saga. É isso aí e até a próxima.

---

← [Criando instância do Umzug](../m13-sistema-de-migracao-com-sequelize/f344-m13-a01-criando-instancia-do-umzug.md) · [Criando migração para a tabela de categorias](../m13-sistema-de-migracao-com-sequelize/f344-m13-a03-criando-migracao-para-a-tabela-de-categorias.md) →
