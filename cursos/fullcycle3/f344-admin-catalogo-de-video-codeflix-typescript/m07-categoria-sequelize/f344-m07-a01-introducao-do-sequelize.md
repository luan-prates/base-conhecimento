---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Sequelize"
aula: 1
titulo: "Introdução do Sequelize"
duracao: "04:10"
status: transcrita
conteudo_id: 11535
video_id: "74bc58ed-c909-469e-9716-75a773b94877"
temas: []
---

# Introdução do Sequelize

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Sequelize](f344-m07-categoria-sequelize.md)

← [Utilizando test data builder no teste do repositório em memória de categoria](../m06-categoria-test-data-builder/f344-m06-a04-utilizando-test-data-builder-no-teste-do.md) · [Criando model de Categoria](../m07-categoria-sequelize/f344-m07-a02-criando-model-de-categoria.md) →

## Transcrição

**[00:00]** Salve, Dez, beleza? Continua essa saga aqui do nosso CodeFlix, nosso admin do catálogo. Agora viramos a chave. Vamos começar a trabalhar para valer com banco de dados. Apesar de a gente não trabalhar ainda com MySQL, daqui a pouco nós vamos agregar, mas nós vamos começar a trabalhar agora com um URM. Como vocês já viram lá no começo do curso, eu falei que a gente vai trabalhar com o SQLite. Acho que eu comentei isso lá. E eu quero que você entenda um pouquinho sobre esse URM e também a gente já vai deixar ele instalado ali na nossa aplicação. Então, bora lá. Aqui está a página do SQLite e eu quero responder aqui uma dúvida que é muito comum. Mas por que vocês estão usando o SQLite?

**[00:48]** Por algum motivo específico? Porque na comunidade Node nós temos vários URMs. Tem URM para tudo quanto é gosto. A escolha do SQLite foi justamente porque ele é um dos projetos mais antigos da comunidade Node e já mais que consolidado para poder trabalhar com banco de dados. Ele trabalha com vários bancos de dados, Oracle, Postgres, MySQL, MariaDB, SQLite, LSQL Server e outros. É um projeto, se eu não me engano, já tem mais de 10 anos. Então, na dúvida, se você quiser agregar esse projeto, ou melhor, esse URM do seu projeto, vai ser interessante. Então, a ideia nossa aqui é pegar o que é mais utilizado na comunidade e trazer aqui para o nosso projeto.

**[01:34]** Não significa necessariamente que seria a melhor escolha, porque a melhor escolha é inteiramente relativa, que não é somente uma escolha técnica. Tem a questão do time, maturidade, o contexto do projeto, enfim. Então, nós vamos usar esse SQLite. E tem um ponto importante sobre a questão do TypeScript, porque ele já tem um suporte nativo ao TypeScript, mas esse suporte ainda é experimental, ele não saiu em definitivo. Então, a gente não vai usar o suporte dele aqui em padrão, mas ele já tem suporte aos chips e tudo mais. Você faz tudo com autocomplete, é bem interessante. Mas, até na própria documentação, o que ele recomenda é que a gente trabalhe com o SQLite TypeScript, que é um pacote construído para poder facilitar mais ainda a integração com o TypeScript.

**[02:29]** A gente trabalha ali, inclusive, com os decorators. No final das contas, com o Nest, debaixo dos panos, vai ser utilizado esse pacote aqui também. Então, vamos instalá-lo aqui no nosso projeto, para deixar tudo bonitinho aqui. A gente vai precisar fazer o seguinte, instalar o SQLite, que é o pacote principal, e o SQLite TypeScript. Então, vai pegar aqui a última versão, que é alguma coisa da versão 6. Vamos ver se ele vai demorar aqui, acredito que não. Então, pegando aqui a versão instalada, só para poder fixar o que a gente está instalando, a versão 6.53 e do SQLite TypeScript 2.1.5.

**[03:22]** Aqui a gente já tem uma tipagem do TypeScript, mas a gente precisa também do pacote de tipos TypeScript do SQLite, ele é separado, então ele fica lá no Typeit da Microsoft. A gente vai fazer aqui o install arroba types SQLite. Então, isso aqui é pacote de desenvolvimento. Pronto, beleza. Então, já estamos com esse pacote instalado, já temos tudo o que a gente precisa. A gente vai gerar a nossa versão do repositório com o SQLite, e vai começar a fazer umas brincadeiras bem interessantes e começar a trabalhar também com os tão famosos testes de integração. Então, pessoal, vamos seguir na nossa saga, é isso aí, e até a próxima.

---

← [Utilizando test data builder no teste do repositório em memória de categoria](../m06-categoria-test-data-builder/f344-m06-a04-utilizando-test-data-builder-no-teste-do.md) · [Criando model de Categoria](../m07-categoria-sequelize/f344-m07-a02-criando-model-de-categoria.md) →
