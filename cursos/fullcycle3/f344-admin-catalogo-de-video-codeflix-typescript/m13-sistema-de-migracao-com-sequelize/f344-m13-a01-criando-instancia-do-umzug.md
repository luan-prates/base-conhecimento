---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Sistema de migração com Sequelize"
aula: 1
titulo: "Criando instância do Umzug"
duracao: "08:04"
status: transcrita
conteudo_id: 11799
video_id: "9656a10a-5898-443e-9c60-eae6d16cf1fa"
temas: []
---

# Criando instância do Umzug

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Sistema de migração com Sequelize](f344-m13-sistema-de-migracao-com-sequelize.md)

← [Aplicando cobertura de código no projeto](../m12-cobertura-de-codigo/f344-m12-a01-aplicando-cobertura-de-codigo-no-projeto.md) · [Criando commando para gerenciar as migrações](../m13-sistema-de-migracao-com-sequelize/f344-m13-a02-criando-commando-para-gerenciar-as-migracoes.md) →

## Transcrição

**[00:00]** Salve, Daz, beleza? Continuamos com o nosso CodeFlip, nosso admin do catálogo. Agora, nós vamos adicionar um sistema de migração ali na nossa aplicação, porque apesar do SQLite conseguir identificar os models e fazer os Create Stables inicialmente, vamos pensar lá na nossa quantidade de produção, à medida que a gente for fazendo manutenção do software, nós vamos excluir tabela, adicionar tabela, adicionar campo, remover campo, enfim, então, ele não vai conseguir atualizar, sincronizar os models com o banco de dados ali. Então, a gente vai ter que criar as migrações, que são arquivos que vão descrever as mudanças nos bancos de dados e a gente vai versionando isso como se fosse um Git.

**[00:50]** E se eu quiser retroceder, retornar ao estado anterior, eu consigo. Então, vamos dar uma olhada aqui nessa lib. O SQLite até tem um sistema de migração, mas ele não tem uma boa compatibilidade com o command-line nem nada. O pessoal acabou criando o OneZug, que permite que a gente pegue as migrações e faça uma execução e tudo mais. Então, vamos instalar esse carinha aqui. A gente vai instalar o OneZug. E dentro do core, nós não temos lá a parte de infra já com...

**[01:39]** o DB, eu vou acrescentar aqui um SQLite. E um arquivo que eu vou chamar de migrator. Então, o nosso intuito aqui vai ser criar uma função que vai chamar migrator. E nós vamos receber aqui dois parâmetros. A instância do SQLite. Que é do tipo SQLite. E algumas opções. Essas opções vão ser do tipo OneZug options. E esse options que está aqui do OneZug, ele acaba colocando essas opções algumas como obrigatórias, mas a gente vai acabar tendo as nossas opções default aqui dentro.

**[02:34]** Então, eu vou aplicar um partial do TypeScript para forçar que todas sejam facultativas. Então, eu estou criando essa função justamente para que quando eu execute ela, eu chame a instância do OneZug. Então, aqui nós vamos passar qual o caminho das migrações. E aqui, ele vai usar uma lib por trás, que eu não lembro o nome de cabeça, mas esse glob aqui é uma lib que ele vai usar para poder identificar os arquivos. Aqui, eu quero fazer o seguinte, as migrações que vão ser os arquivos, elas vão ficar sempre em todas as pastas.

**[03:19]** Daqui a pouco, a gente vai ter Cast Member, Gênero, Vídeo. Então, vai ser qualquer pastinha. Vou colocar uma expressão regular, asterisco, vai para a barra infra, barra db, SQLise, barra migrations. Então, a gente vai estabelecer isso como o padrão. Vai ter uma barra migrations aqui. E aí, eu quero pegar qualquer arquivo que seja, tem o final, JS ou TS. Por quê? Quando a gente estiver em desenvolvimento, eu posso rodar isso aqui, ele vai pegar o arquivo TS. Quando ele estiver em produção, ele vai pegar apenas o arquivo JavaScript.

**[04:07]** Então, a gente já deixa essa configuração que vale para os dois. Aí, eu vou colocar aqui o cwd, que é a pasta onde ele vai começar a fazer a busca. Então, eu posso usar o join do Node para poder pegar o meu diretório atual. E se a gente considerar que o número de diretórios seriam quatro diretórios, então, vamos colocar assim. Um. Um, dois, três, quatro. Se eu botar quatro diretórios, estando aqui onde eu estou, então, vou retornar.

**[05:00]** Um, dois, três. Em shared, ele vai retornar para core, então, está certo. O princípio aqui está ok. Também, depois, quando a gente executar isso na Zika, a gente conserta. Aí, eu quero que ele ignore algumas coisas, eu tenho que tomar cuidado. Eu quero que ele ignore qualquer arquivo que termine com um .d, .ts, eu tenho que tomar cuidado, porque principalmente em produção, como ele vai acabar gerando aqui os arquivos, ele pode gerar os arquivos de mapa, de definição, apenas de tipagem do JavaScript. Então, esses arquivos podem estar presentes.

**[05:49]** Aqui, eu tenho que ignorar esses caras. Às vezes, eu posso ter dentro de algum diretório também um index.ts, que aqui ele pegaria um index.ts, não sei que eu colocaria um nome específico, um prefixo para as migrações, mas eu não quero fazer isso. Já que eu estou ignorando um .ts, eu vou ignorar um .js também. Foi de bola. Então, essa aqui é a parte das migrações. Agora, o contexto vai ter o próprio SQLite. Essa instância aqui vai ser passada para as migrações, para a gente poder usar e criar as tabelas e tudo mais.

**[06:36]** O storage disso vai ser um new SQLite storage, passando o próprio SQLite. E aqui é justamente onde eu vou armazenar a execução dessas migrações. Ele vai criar uma tabela, eu não lembro exatamente o nome, mas ele vai criar uma tabela de migração. Ele vai colocando lá toda a migração executada, ele registra em um banco de dados, então ele sabe qual que ele executou, qual que ele não executou. O logger disso, para a gente poder ver, eu vou usar o próprio console do JavaScript. E com as opções ali em cima, eu posso pegar as opções que vieram, que eu não tenho certeza se ela vai ser passada ou não, que ela não vai ser obrigatória. Então, eu posso colocar aqui um REST Operator com um options ou com um objeto vazio.

**[07:30]** Pronto. Então, isso aqui define essa função que vai sempre retornar à instância do Unzug. Aí eu vou definir como que a gente vai fazer essa execução. Esse aqui é o primeiro ponto. Já está bom aqui nessa aula para a gente poder ter essa primeira ideia. Aí depois nós vamos criar um comando personalizado para poder ficar rodando essas migrações e tudo mais. Então, vamos evoluir nossa saga, pessoal. É isso aí e até a próxima.

---

← [Aplicando cobertura de código no projeto](../m12-cobertura-de-codigo/f344-m12-a01-aplicando-cobertura-de-codigo-no-projeto.md) · [Criando commando para gerenciar as migrações](../m13-sistema-de-migracao-com-sequelize/f344-m13-a02-criando-commando-para-gerenciar-as-migracoes.md) →
