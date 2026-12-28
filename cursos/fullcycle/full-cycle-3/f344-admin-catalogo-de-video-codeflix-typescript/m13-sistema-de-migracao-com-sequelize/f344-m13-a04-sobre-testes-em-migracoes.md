---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Sistema de migração com Sequelize"
aula: 4
titulo: "Sobre testes em migrações"
duracao: "04:11"
status: transcrita
conteudo_id: 11802
video_id: "18346f0b-2928-42be-abb0-e6e186b3e489"
temas: []
---

# Sobre testes em migrações

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Sistema de migração com Sequelize](f344-m13-sistema-de-migracao-com-sequelize.md)

← [Criando migração para a tabela de categorias](../m13-sistema-de-migracao-com-sequelize/f344-m13-a03-criando-migracao-para-a-tabela-de-categorias.md) · [Sobre testes e sincronização do banco de dados com migrações](../m13-sistema-de-migracao-com-sequelize/f344-m13-a05-sobre-testes-e-sincronizacao-do-banco-de-dados.md) →

## Transcrição

**[00:00]** Salve, Daz, beleza? Continuando essa saga aqui do nosso CodeFix, assistindo o catálogo. Nessa aula, eu quero falar sobre os testes de migração, porque eles são importantes também, à medida que você vai desenvolvendo, você vai criando a migração para adicionar um campo, adicionar tal coisa no banco de dados. Então, testar essas migrações também são importantes. E, no caso das migrações, a gente pode testar elas, não necessariamente porque a gente está fazendo um teste end-to-end, a migração, não é o processo do software, mas um teste de integração que envolve o MySQL. Então, eu posso criar um teste que vai executar as migrações baseado no número que eu já espero. Eu posso verificar se ele executou X migrações, se não deu nenhum erro, ok.

**[00:53]** E eu posso fazer o DAO também, para ver se o DAO está ok, porque, à medida que a aplicação cresce, algo que é muito comum, a gente vai meio que fazendo o up sempre funcionar, e o DAO não funciona por algum motivo, e aí você está ali em desenvolvimento, você quer desfazer o seu banco e refazer de volta, fica dando vários erros na hora de executar. Então, isso tem que fluir muito bem. Vamos aqui no VS Code. Eu não vou fazer essa implementação aqui, a gente pode deixar também para uma parte extra. Com todo o conhecimento que vocês já adquiriram aqui, você pode fazer isso. Não é necessário fazer isso no Nest. A gente pode usar aqui apenas o Core, ou pode usar o Nest também, fazendo um teste aqui do módulo.

**[01:45]** Esse migrations, na verdade, aqui, eu tenho que até remover. Ele vai ser imprimido no controle de versão. Mas eu poderia criar um teste desse módulo para poder fazer a avaliação da execução das migrações. É no Core também, mas a gente tem que criar a instância do SQLite. Já tem aqui o migrator, na verdade, aqui. Passa-se ali, e a partir desse cara, quando... Aqui não vai rolar. Vamos fazer um migrator.

**[02:34]** Eu vou ter aqui os métodos. Então, no código, eu consigo forçar a execução dessas migrações. Eu tenho o up, tenho o down. Então, quando eu faço o up, nós temos uma promessa. Então, aqui, ele vai retornar metadados. Vamos colocar aqui o result. A posição é zero. Eu consigo saber o nome da migração que executou, qual é o caminho dela, e como é um array, o número de migrações que foram executadas. A mesma coisa com o down. A gente tem o name e o path, mas também a gente tem outros métodos que podem ser usados.

**[03:23]** Depois de executar tudo, eu posso analisar que o pending também é outro método que eu posso executar. Ele vai olhar migrações que estão pendentes. Aqui também. Ele vai retornar o name e o path. Enfim, a gente consegue forçar isso no meio do código, claro, passando, forçando o MySQL. Eu quero testar direto com o MySQL. O SQLite não me importa muito. Então, deixo essa tarefa aí para vocês. Se vocês tiverem alguma dúvida sobre isso, quiser mostrar a implementação, a gente está disponível ali no fórum. Eu posso acrescentar isso aqui depois para vocês. Mas show de bola, pessoal. Então, vamos evoluir nossa saga. É isso aí.

**[04:09]** E até a próxima.

---

← [Criando migração para a tabela de categorias](../m13-sistema-de-migracao-com-sequelize/f344-m13-a03-criando-migracao-para-a-tabela-de-categorias.md) · [Sobre testes e sincronização do banco de dados com migrações](../m13-sistema-de-migracao-com-sequelize/f344-m13-a05-sobre-testes-e-sincronizacao-do-banco-de-dados.md) →
