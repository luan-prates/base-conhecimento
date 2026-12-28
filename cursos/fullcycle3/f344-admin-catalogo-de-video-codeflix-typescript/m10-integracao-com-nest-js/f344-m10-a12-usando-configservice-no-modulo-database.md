---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Integração com Nest.js"
aula: 12
titulo: "Usando ConfigService no módulo Database"
duracao: "12:05"
status: transcrita
conteudo_id: 11623
video_id: "b9274c59-b5e5-47a2-aa2d-8b6736e7a027"
temas: []
---

# Usando ConfigService no módulo Database

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Integração com Nest.js](f344-m10-integracao-com-nest-js.md)

← [Validando valores das configurações](../m10-integracao-com-nest-js/f344-m10-a11-validando-valores-das-configuracoes.md) · [Integração com MySQL, tmpfs e docker por ambiente](../m10-integracao-com-nest-js/f344-m10-a13-integracao-com-mysql-tmpfs-e-docker-por-ambiente.md) →

## Transcrição

**[00:00]** Salve, Daz, beleza? Continuando essa saga aqui do nosso CodeFix, nosso admin do catálogo, agora que nós já temos módulo de banco de dados separado, módulo de configuração, estamos validando os dados, nós vamos usar o Config Service lá no nosso módulo de banco de dados para poder dinamizar a nossa configuração e trabalhar dentro lá do nosso pilar do 12-factor, que é a configuração. Então, bora lá fazer isso. A gente tem aqui o nosso DatabaseModule e aqui entra o problema logo de cara, porque olhando para o AppModule, eu estou chamando o ConfigModule, depois o DatabaseModule. Como que eu vou usar o ConfigService aqui?

**[00:49]** Não vou usar o ConfigService, eu posso usar um ProcessEnv. Aqui, por exemplo, ProcessEnvDBVendor, acho que é assim que a gente colocou. Eu poderia utilizar essa informação aqui, mas aqui tem uma cilada. Porque olha o import como que ele está aqui. O DatabaseModule está antes do ConfigModule. Então, esse código aqui, ele não é executado quando isso aqui executar, esse código que ele é executado no momento em que eu estou fazendo o import, carregou o arquivo. Então, eu já estaria tentando ler uma variável de ambiente, está vendo o problema de variável de ambiente? Estaria tentando ler a variável de ambiente antes da leitura do ConfigModule aqui, dele ler o arquivo.

**[01:42]** Então, isso aqui não funciona. Isso aqui não funciona. Funcionaria se eu colocasse o SQLiteModule sendo carregado aqui diretamente, porque a gente vai usar os valores depois de isso aqui ser estabelecido, porque isso aqui já é executado ali na hora. Então, quando a gente precisar do ConfigService para poder trabalhar com a montagem das nossas configurações, ao invés, você vai ver isso em qualquer lib. Você vai ver o forRootAsync, que vai montar o módulo de forma assíncrona e aí muda aqui o cenário, porque as configurações, agora que a gente vai passar aqui, vão ser uma Factory.

**[02:28]** Então, dessa Factory, deixa o Copilot... O Copilot está me trolando aqui. Então, agora essas configurações vão ser uma Factory que vai permitir que a gente tenha um inject para poder injetar alguma coisa ali nessa Factory. Então, aqui a gente vai passar o ConfigService que é um serviço global, então, ele é acessível aqui de forma direta. Então, eu recebo esse ConfigService aqui que vai ser do tipo ConfigService, muito importante tipar. E a gente vai colocando as informações aqui. Então, o dialeto, como que o dialeto é? O dialeto vai ser ConfigService e aqui que entra o que eu falei na aula passada.

**[03:16]** Aqui, como que eu vou pegar sem ter autocomplete, sem ficar consultando? A ideia me deu uma ajuda, mas olha só, muito difícil. O que ele está me dando não é autocomplete lá do meu tipo aqui. Cadê o nosso configmod? Não é autocomplete disso aqui. Ele está pegando da própria ideia. Então, aqui a gente pode usar justamente aquele type que está aqui. Ele está segmentado para nos ajudar a fazer esse configDB skin e a gente pode usar aquele tipo que está aqui. configDBSchema, mas eu vou chegar aqui embaixo e vou colocar assim, configSchematype que ele vai ser, no momento, igual ao... Por que que a minha ideia não está dando autocomplete aqui?

**[04:07]** Vai ser igual ao dbSchematype. Na verdade, é um type, por isso que eu acho que ele não deu autocomplete. Esse carinha aqui eu quero exportar. O de cima também poderia. Mas depois, quando eu tiver outro conjunto de configurações, nós vamos fazendo a união aqui com o TypeScript e aí ele vai juntando tudo. Aqui, eu utilizo um generic nesse... Aí o generic mais uma vez. Agora, o que é legal é que eu tenho autocomplete. Então, aqui eu uso o dbVendo. Agora, eu tenho mais confiança em como capturar essas informações. Mas aqui, o pessoal tem que tomar cuidado, porque para a SQLite e para a MySQL, vão ser configurações diferentes. Então, na verdade, vai ser melhor, ao invés de passar o objeto diretamente, eu vou colocar abre e fecha chaves e eu quero olhar se o meu configService getDbVendor vai ser igual a SQLite.

**[05:18]** Se for SQLite, vai ser uma coisa que a gente vai fazer. Se for MySQL, vai ser outra coisa. Caso contrário, aí vai ser um invalid. A gente pode colocar aqui unsupported database config. Pode até colocar a configuração. Eu vou aceitar aqui a sugestão dele, ficou legal. Aí eu passo aqui o meu valor. Inclusive, vamos pegar aqui dbVendor, que fica mais fácil para a gente poder lidar.

**[06:10]** Então, aqui dbVendor e aqui embaixo, que fica em line aqui, mais elegante o código, dbVendor. Se for SQLite, a gente vai querer retornar aqui o dialeto, que a gente vai usar o config. Na verdade, o dialeto, se já é SQLite, nem precisa. O host, a gente vai ter que é o dbHost. Models já está ali em cima, a gente precisa. O login também a gente precisa e o autoloadModels. Se caso for MySQL, vai ser essas mesmas configurações, porém com mais coisas.

**[06:55]** Então, aqui a gente vai ter MySQL. Aí eu tenho o host. Vou colocar aqui a porta. A porta seria interessante... Isso aqui também foi até uma questão que eu não falei. Quando a gente recebe a porta, por a gente ter configurado que ela é um número inteiro aqui, eu não preciso me preocupar, que eu já vou receber ela como inteiro. Então, olha que legal isso aqui. Na verdade, não é porque o tipo é número. A tipagem não significa que para valer está sendo isso, mas ele já faz a conversão. Então, a gente vai ter isso. Aí vai faltar o username, vai faltar o password. Aí tem o model. Tem o dialeto, o host, o database, o username, o password, a porta.

**[07:49]** São 1, 2, 3, 4, 5, 6, 7, 8, 9. Deixa eu contar aqui. 1, 2, 3, 4, 5, 6, 7, 8. Está faltando o database. Show de bola. Então, agora o módulo tem um pequeno delay para poder ser carregado, mas isso aqui faz parte do jogo, porque ele está carregando de forma assíncrona. Então, posso ter um monte de módulos carregando de forma assíncrona, dependendo do config e service. E como a gente não tem teste ainda específico para o database e módulo, nem para o config, mas a gente já consegue avaliar isso diretamente aqui no TestWatch lá naquele categório, no teste do controller.

**[08:39]** Na última aula, a gente tinha colocado o db-vendor inválido. Então, aqui vai ter que ser psicolite. Vou matar aqui o teste de rodar de novo. Pronto, passou. Então, aqui eu já tenho uma confiança muito grande que essa configuração está ok. Inclusive, a gente tem aqui o nosso console log, depois eu vou remover isso aqui. Então, a tendência, sempre quando a gente precisar, nesses módulos aqui do config e service, vai ser sempre fazer um for root async ou um for feature também, que pode ter uma opção. E sempre quando precisar disso aqui em um serviço interno, nós sempre vamos usar o config e service.

**[09:26]** A gente não vai usar a variável de ambiente, porque isso aqui vai nos dar o poder que eu posso chegar aqui, eu posso passar as configurações usando o expand variables. Por exemplo, essa configuração aqui permite que eu passe as... Não essa configuração. Qual que é que eu posso passar? Tem uma configuração aqui entre essas que eu posso passar as variáveis diretamente. Deixa eu acessar isso aqui. Aqui é o env, validate não.

**[10:14]** Aqui é o load. É aqui que eu posso passar. Inclusive, vamos pegar essa parte aqui. A documentação. Verificar aqui o load. Eu posso ter um arquivo separado, ele está separando aqui as configurações, mas imagine que no teste eu queira fazer... Eu não quero variável de ambiente. O teste ali é específico para um cenário. Então, eu já passo essas determinadas configurações. Ver como que, seguindo aquele tool factor aqui, a gente usa variável de ambiente como meio principal para prover essas configurações, mas se eu quiser usar aqui um meio direto, eu posso.

**[11:05]** Na verdade, eu prendi a minha aplicação ao serviço de configuração que usa variáveis de ambiente. Talvez a forma que você está utilizando as configurações da sua aplicação esteja totalmente presa a variável de ambiente e está te prendendo, principalmente, para poder trabalhar com testes, porque variável de ambiente é muito bom para a gente poder dinamizar os ambientes, mas ali no teste, no momento que você precisar de algumas coisas, aí fica complicado. Então, pronto, já fizemos essa configuração aqui. Essas aulas são muito esclarecedoras quanto a boas práticas no Nest. Tive bastante atenção nessas aulas. Espero que vocês tenham entendido. E agora, nós vamos nos preocupar em terminar de montar ali os serviços do nosso Nest e também testar aqui o database módulo e o config, pessoal, para a gente poder encerrar o nosso módulo.

**[12:00]** Então, vamos continuar essa saga. É isso aí e até a próxima.

---

← [Validando valores das configurações](../m10-integracao-com-nest-js/f344-m10-a11-validando-valores-das-configuracoes.md) · [Integração com MySQL, tmpfs e docker por ambiente](../m10-integracao-com-nest-js/f344-m10-a13-integracao-com-mysql-tmpfs-e-docker-por-ambiente.md) →
