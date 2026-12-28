---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure Genres"
aula: 4
titulo: "Criando as migrations do agregado genre"
duracao: "05:32"
status: transcrita
conteudo_id: 8791
video_id: "af52155b-582f-4629-9b19-2840125400e2"
temas: []
---

# Criando as migrations do agregado genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure Genres](f330-m12-infrastructure-genres.md)

← [Criando a entidade jpa da genre](../m12-infrastructure-genres/f330-m12-a03-criando-a-entidade-jpa-da-genre.md) · [Executando as migrations do agregado genre](../m12-infrastructure-genres/f330-m12-a05-executando-as-migrations-do-agregado-genre.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai criar os nossos migrations para o nosso agregado de gênero, para a tabela gênero e para a tabela pivot. Então, vamos lá, vamos abrir a infraestrutura src, main, resources, db, migration. A gente teve aqui o inicial, que foi o da categoria, então a gente vai criar um outro, vamos criar aqui um file chamado v2, underline, underline, create-gênero-aggregate.sql Legal, o que a gente vai colocar aqui então? Vamos começar colocando create-table, vamos criar a tabela gêneros, abre parênteses, id, var char 36, que vai ser o uuid, not nulo, primary key, que é a chave primária, name, var char 255, not nulo, legal, active, boolean, not nulo também, default true, então por padrão ele vai ser criado ativo, caso não, set, mas a gente sempre seta created-at, ele vai ser date-time 6, como a gente especificou, not nulo,

**[01:42]** updated-at e o deleted-at aqui também, só que o deleted pode ser nulo, legal. Agora a gente precisa criar a nossa tabela pivot, então gêneros, categories, que foi como a gente nomeou lá, gênero-id, ele vai ser um var char 36, not nulo, vou duplicar a linha aqui com o command-D, category-id, var char 36, not nulo, e aí agora a gente, deixa eu colapsar pra gente focar aqui no centro da tela, e agora a gente vai trabalhar nas constraints.

**[02:38]** Então a primeira constraint vai se chamar idx, de index, gênero, singular, gênero-category que basicamente vai ser uma unique entre gênero-id e category-id, pra que eu não tenha duplicado as rows, bacana. Agora vamos trabalhar numa foreign key, uma chave estrangeira, chamada gênero-id que vai ser uma foreign, uma chave estrangeira, remapeando a nossa coluna gênero-id pra tabela gêneros, referenciando a coluna id, e aí um delete cascade, ou seja, o nome da minha constraint ela vai ser uma chave estrangeira que é referenciando a minha coluna gênero-id da minha tabela, referenciando a tabela de gêneros na coluna id, e se o gênero for deletado, eu quero que ele seja propagado, aqui pra minha querida tabela pivô. A mesma coisa a gente vai ter pro category-id aqui.

**[04:08]** Então, category-id, foreign key, category-id, que é a minha tabela aqui, pra tabela de category, ela não tá no plural, depois a gente tem que corrigir isso aqui, vamos só até conferir, ela tá no singular, depois a gente tem que corrigir, mas referenciando ao id dela também. Legal. Bom, assim como a gente fez o script de migração, é bacana que a gente faça o script de rollback, de deleção, pra caso aconteça alguma coisa errada, a gente já comentou sobre isso, então no Flyway, o rollback, ele é pago, ele é uma feature do Enterprise, mas mesmo que seja, é interessante a gente ter aqui os nossos scripts de rollback, porque nem que a gente execute manualmente, já que o Flyway não vai ser executado, mas é bom a gente já gerar aqui. É mais fácil, né, então é mais rápido, caso dê algum problema, a gente só copia e cola isso aqui lá no Workbench e executa tudo.

**[05:15]** Legal. Bom, já está aqui o nosso script e estamos prontos para dar continuidade. Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Criando a entidade jpa da genre](../m12-infrastructure-genres/f330-m12-a03-criando-a-entidade-jpa-da-genre.md) · [Executando as migrations do agregado genre](../m12-infrastructure-genres/f330-m12-a05-executando-as-migrations-do-agregado-genre.md) →
