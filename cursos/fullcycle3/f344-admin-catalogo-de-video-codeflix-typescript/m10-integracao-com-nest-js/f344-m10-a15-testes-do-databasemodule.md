---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Integração com Nest.js"
aula: 15
titulo: "Testes do DatabaseModule"
duracao: "06:18"
status: transcrita
conteudo_id: 11626
video_id: "43d97c77-77c5-4047-9454-63e09c3ab137"
temas: []
---

# Testes do DatabaseModule

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Integração com Nest.js](f344-m10-integracao-com-nest-js.md)

← [Testes do ConfigModule](../m10-integracao-com-nest-js/f344-m10-a14-testes-do-configmodule.md) · [Organizando pastas dos modulos do Nest.js](../m10-integracao-com-nest-js/f344-m10-a16-organizando-pastas-dos-modulos-do-nest-js.md) →

## Transcrição

**[00:00]** Salve, Zé. Beleza? Continuando a nossa saga aqui no nosso CodeFlix, assistindo o catálogo, agora vamos para os testes do DatabaseMod. Muito importante a gente ver ali se a conexão com o SQLite e com o MySQL está funcionando. Agora a gente tem o MySQL aí para poder usar e lambuzar. Então, vamos aqui para o nosso teste. Eu já criei também os testes aqui. Nós vamos fazer algumas coisas juntos. Tem uma pastinha de teste aqui para o nosso teste. Esse teste aqui já envolve um teste de integração. Apesar de eu ter colocado aqui UNIT exatamente para só simbolizar que a gente está trabalhando ali diretamente com o módulo. Tem momentos que isso aqui acaba colidindo esses conceitos.

**[00:47]** Mas primeiro teste para o SQLite em memória. Então, estou determinando aqui uma conexão justamente para poder avaliar que se eu criar um módulo passando o DatabaseMod em que no for root eu vou incidir diretamente nele, eu não vou deixar ele ler os envs. Então, vou falar que ele é global para poder ser o config service acessível aqui no DatabaseMod. Aí eu quero que ele ignore envfiles, envvars. Não quero que ele valide nada. Por isso que é bom aquela configuração que a gente fez no ConfigMod porque eu posso sobrescrever tudo. E aqui no load, eu estou passando as configurações que ele vai carregar exatamente daqui.

**[01:38]** Então, no final das contas, se aqui não deu erro, a gente vai avaliar a conexão com o SQLite para poder pegar a instância dessa conexão como serviço. A gente usa esse token aqui. A gente já conversou disso aqui no curso. Ele vai acabar criando um nomezinho que está registrado como serviço da nossa conexão. Então, avalia se a conexão está definida porque às vezes a gente pode pegar aqui um undefined por qualquer motivo, vê ali o dialeto se é MySQL, o host é memory, já está ótimo. Depois fecha a conexão. Cuidado quando você começar agora a trabalhar com isso aqui no NERSC porque à medida que você esquece de fechar conexões, vai ter conexões abertas, promessas não fechadas e tudo mais.

**[02:23]** E aí acaba tendo riscos de coisas sendo executadas após o close do teste e aí vai ter vazamento de memória, os testes vão ficar travados. Tem que tomar muito cuidado com isso. Então, a gente vai fazer o mesmo teste para o MySQL. Determina ali a conexão. E aqui nós vamos passar, obviamente, mais informações. Inclusive, vamos fazer aqui uma mudança no env de teste do MySQL. Ali eu estava utilizando aqui teste, eu vou utilizar esse mesmo nome. Poderia ter dois bancos, um para dev e outro para testes. Não tem problema nenhum. Poderia ter uma opção que aqui, no momento que o container subisse, eu gerasse múltiplos bancos, mas eu não consigo fazer isso aqui.

**[03:12]** Eu tenho que trabalhar, nesse caso, com um volume. Vou deixar essa informação aqui, volumes. A gente vai colocar, por exemplo, um... O Copilot é sensacional. Aponta uma pasta qualquer aonde eu vou ter scripts.sql e aponta para um entry point em it.d. Ele vai executar somente quando o banco de dados ainda não existe. Então, pode ter scripts ali, create database, etc., para poder criar vários bancos de dados. Mas aqui também, no meu teste, eu poderia fazer a criação de vários. Mas aqui a gente vai usar sempre o microvideos como padrão, o root e o host, com cuidado sempre, porque a gente já explicou isso aqui no Full Cycle em vários lugares.

**[04:03]** Não é localhost. Localhost não sai do container, tem que ser db, que é o mesmo nomezinho do serviço. E aí ele vai carregar aqui com esse autoload models, ele vai fazer lá o sync, ele vai criar todas as tabelas. E aqui já deu erro. Por que deu erro? Porque na hora que a gente vai rodar o teste, eu não tenho nenhum pacote que faz ali... Tem o driver para fazer a comunicação com o MySQL. Então, a gente tem que fazer a instalação desse carinha aqui. Vamos fazer um npm install. MySQL 2. Ele já vai ficar ali. Então, agora vamos rodar o nosso teste novamente. Pronto.

**[04:51]** Passou. Então, aqui eu já sei que a minha conexão com o MySQL está ok. Ele já criou as tabelas lá no nosso banco de dados. Inclusive, a gente consegue... Lembra lá do ateste que eu falei? Vamos só fazer uma verificação aqui. Fazer um ateste em new window. Ele vai abrir aqui para a gente. Aí eu vou fazer o MySQL, menos o root, menos proot, use microvideos, show tables. Opa, show tables. Está ali, né? Até agora, se eu quiser fazer um describe na tabela, tenho aqui todos os campos presentes. Então, está lá o categoria ID, que é um char 36, por causa do UID que ele criou, nome, etc.

**[05:44]** Então, está tudo ok, tudo testado, pessoal. Nós temos, então, a nossa integração pronta. Estamos prontos para poder fazer agora a nossa API de categoria. Na última aula aqui do módulo, eu só quero fazer uma organização aqui dessas pastas, porque vai começar a ficar confuso esses conceitos aqui de... Ah, tem categories, mas categories é o do core ou não é o do core? É o módulo do nest, tem config, enfim. Na próxima aula, a gente termina isso. Então, é isso aí e até a próxima.

---

← [Testes do ConfigModule](../m10-integracao-com-nest-js/f344-m10-a14-testes-do-configmodule.md) · [Organizando pastas dos modulos do Nest.js](../m10-integracao-com-nest-js/f344-m10-a16-organizando-pastas-dos-modulos-do-nest-js.md) →
