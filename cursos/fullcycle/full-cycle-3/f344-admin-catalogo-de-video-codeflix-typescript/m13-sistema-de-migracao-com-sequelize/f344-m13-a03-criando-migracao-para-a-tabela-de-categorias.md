---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Sistema de migração com Sequelize"
aula: 3
titulo: "Criando migração para a tabela de categorias"
duracao: "09:53"
status: transcrita
conteudo_id: 11801
video_id: "612ebf4e-df4f-4361-9f93-d5baa8b78a72"
temas: []
---

# Criando migração para a tabela de categorias

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Sistema de migração com Sequelize](f344-m13-sistema-de-migracao-com-sequelize.md)

← [Criando commando para gerenciar as migrações](../m13-sistema-de-migracao-com-sequelize/f344-m13-a02-criando-commando-para-gerenciar-as-migracoes.md) · [Sobre testes em migrações](../m13-sistema-de-migracao-com-sequelize/f344-m13-a04-sobre-testes-em-migracoes.md) →

## Transcrição

**[00:00]** Salve, Deus! Beleza? Continuando essa saga aqui no nosso CodeFix, nosso admin do catálogo. Agora que nós já temos o comando do Onzag funcionando ali com o Nest, nós podemos rodar, executar migrações, criar uma nova migração, nós vamos criar a migração da tabela de categoria e já deixar isso pronto para que a gente sempre rode. Essas migrações podem rodar em desenvolvimento, mas já vai ser o sistema lá para poder versionar o nosso banco de dados em produção. Então, bora lá. A gente vai rodar o npm run-migrate-ts. A gente viu que tem que escolher um desses comandos aqui. Não tem muita coisa, né? Então, eu vou criar um create e vamos ver aqui as opções.

**[00:47]** Inclusive, tem que tomar cuidado, porque sempre eu tenho que passar o "--help com duplo dash", para ele poder mostrar as opções. Então, eu tenho aqui algumas opções para poder criar essa migração. O nome dela passa com o "--name". A cada criação de migração, ele vai colocar ali um timestamp para poder saber a sequência das migrações. Então, vai criar uma data, posso colocar pasta, posso habilitar extensão e outras coisas também. Então, a gente vai passar aqui um "--name". E o importante, a minha opinião sobre isso, sobre migrações, é a gente criar um nome sugestivo. Então, coloque o nome do que você está fazendo.

**[01:33]** CreateCategoryStable. Nosso objetivo é esse. Aí, aqui eu tenho que passar esse do folder. Posso colocar, não vou digitar o caminho completo aqui, a gente move que é mais fácil. Na verdade, eu vou criar.ts. Aí, ele criou aqui para a gente dentro da pastinha source. Então, está vendo aqui o timestamp que ele cria. Ele coloca ali, inclusive, o formato de migração. O formato ali, ISO. Então, a gente vai mover. Tem que tomar cuidado, porque tem que respeitar esse caminho aqui.

**[02:23]** Então, vai ser dentro de Category, Infra, Sequalizing, Migrations. E aí, eu coloco esse arquivo aqui. Então, a gente está... Às vezes, em algumas aplicações, a gente tende a centralizar essas migrações em uma pasta só, também que é uma outra forma de trabalhar. Mas aqui, a gente vai fazer essa separação pelos módulos. Não tem problema nenhum também, que as nossas migrações vão sempre ser ordenadas. Então, eu já movi aqui. Ele já criou tudo o que a gente precisa para poder trabalhar. Então, tanto aqui nesse migration do up e do down, o up é quando eu executo, o down é quando eu reverto, nós vamos trabalhar com a instância do Sequalize.

**[03:12]** Então, a gente vai colocar aqui um generic, os dois. E aqui no up, nós vamos, então, colocar a nossa lógica. Então, aqui eu vou colocar um async, em que eu vou colocar um async, em que o contexto vai ser do tipo Sequalize ali de cima, e aí tem a lógica. Aí, aqui nessa arrow function que nós temos, nós vamos chamar aqui o Sequalizing. Na verdade, aqui eu quero... Na verdade, é um alias, não é o tipo.

**[04:00]** O contexto é o Sequalizing. Então, eu quero pegar aqui o Care Interface, que vai permitir que a gente faça o Create Table, passe o nome da tabela e os campos pertinentes. Então, nós vamos ter aqui um objeto, e a gente vai passar todos os campos. Eu até peguei todos esses campos aqui, que não convém ficar digitando. Então, importa se eu leio o Data Type, então, tem o Category, o ID, o nome, a descrição, o Executive Created As, a gente vai colocar qual o tipo do campo, por causa do nome lá, que é 255, que vai acabar se transformando em um Varchar. Então, coloca-se dessa forma. A data aqui, para a gente não trabalhar com Time Zone, eu estou colocando apenas com um tamanho 3.

**[04:54]** Inclusive, deixa eu até verificar no model que eu fiz isso. O que tem que a gente prestar atenção é que isso aqui, os tipos têm que estar idênticos a essa parte. Então, aqui, nós vamos colocar um Await, porque ele vai executar isso com uma promessa. E no caso da reversão, o que seria reverter essa migração? Fazer a tabela. Então, Await, Recolize Carrier Interface, Drop Table. O Down não é necessariamente obrigatório, mas ele vai executar isso aqui e vai tirar o registro da migração lá de dentro da tabela.

**[05:46]** Maravilha. Então, nós já temos aqui a nossa migração. Vamos mudar aqui para... Mais QL. Aqui eu vou colocar para ele não fazer um autoload dos models. E aqui vai ser DB somente. Aí, seria interessante que eu pegasse aqui a... Mais QL. Mais QL... Cadê ele? Tenho ele rodando por aqui. Esse aqui.

**[06:34]** Vamos fazer um ateste em Window, que a gente pode fazer um command line lá. Então, mais QL menos o root menos proot. Vamos fazer isso aqui. Vamos fazer um Use in Microvideos. Control Tables. A gente tem a nossa tabela aqui. Então, vamos fazer um Drop Table em Categories. Maravilha. E agora a gente volta aqui para a nossa aplicação. Aí, deixa o mais QL lá, que a gente pode rodar a qualquer momento que a gente quiser. E agora...

**[07:22]** No caso do upping... Vamos até fazer um pending aqui, que ele vai listar as migrações pendentes. Ele conseguiu pegar a minha migração. Então, ótimo. Agora, a gente vai fazer um upping. Ele conseguiu aplicar. Vamos dar uma olhada aqui se ele criou lá. Então, ele tem... SQLize Mera, que é a tabela que ele gerencia. E vamos fazer um Describe em Categories, que ele vai mostrar todos os campos. Então, o UID, Descrição que não é obrigatória, e tudo certinho.

**[08:11]** DateTime com 3. Demorou um pouquinho para poder... sair, mas ele mostra... Eu tenho eventos, inclusive, nesse Anzug. Eu posso me inscrever no evento. Tem o Migrating, o Migrated. Então, eu posso me inscrever no Anzug. Quando o up foi executado, eu consigo fazer outras coisas aqui. Se eu quiser fazer... o Down, aí ele faz o Down. Tem como eu colocar quantos steps para trás eu quero fazer o Down. Se eu só quero fazer o Down última, tem que tomar cuidado para não reverter tudo. Imagina, eu estou executando isso em uma quantidade produtiva.

**[09:00]** A gente tem que exatamente saber o que... está sendo feito. Mas agora já está pronto para as outras tabelas. É só criar a migração e já vai funcionar. E tem o Migrate.js também, que a gente vai executar... lá em produção. Se eu entrar em um container da vida e fazer a execução, Migrate 2.js, porque a gente não vai estar lá com a tabela. Então, a gente vai executar a execução Migrate 2.js, porque a gente não vai estar lá com o test. Apesar que o projeto TS vai estar lá, mas poderia a gente, em produção, nem instalar TypeScript, nem nada. Por isso que a gente habilitou esse Migrate.js 2.js aqui.

**[09:46]** Show de bola, pessoal. Então, concluí isso aqui. Vamos continuar nossa saga. É isso aí. E até a próxima.

---

← [Criando commando para gerenciar as migrações](../m13-sistema-de-migracao-com-sequelize/f344-m13-a02-criando-commando-para-gerenciar-as-migracoes.md) · [Sobre testes em migrações](../m13-sistema-de-migracao-com-sequelize/f344-m13-a04-sobre-testes-em-migracoes.md) →
