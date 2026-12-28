---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Parametrizações da camada de Infra"
aula: 9
titulo: "Criando as tabelas de relacionamentos entre vídeos categorias genres e castmembers"
duracao: "03:46"
status: transcrita
conteudo_id: 8826
video_id: "88fa2e0a-ef6f-4dca-98ec-78413f929894"
temas: []
---

# Criando as tabelas de relacionamentos entre vídeos categorias genres e castmembers

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Parametrizações da camada de Infra](f338-m27-parametrizacoes-da-camada-de-infra.md)

← [Definindo a estrutura da tabela das imagens do vídeos](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a08-definindo-a-estrutura-da-tabela-das-imagens-do.md) · [Criando os relacionamentos entre as tabelas nos models](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a10-criando-os-relacionamentos-entre-as-tabelas-nos.md) →

## Transcrição

**[00:00]** agora o que a gente precisa fazer também é justamente as tabelas que vai fazer o relacionamento de management entre vídeos e, por exemplo, categorias, genres e cast members, então faltam essas tabelas para fazer o pivô, é uma granoide das duas tabelas, então, vamos começar primeiramente a fazer o nosso relacionamento entre vídeo e categoria, vamos pegar PHP, artisan, make, dois pontos migration, vamos pegar o nosso migration, que é o nosso create, no caso, categória, no singular, vídeo, table, o nosso arquivo de migration, a ele aqui, o nome da tabela ficou certinho, categoria, vídeo, que é o nome das duas tabelas no singular, e aqui a gente já tem outros relacionamentos de management, deixa eu pegar aqui que facilita pra gente, aqui, esse aqui, de categoria com o genre, basicamente eu vou ter o id da categoria, já criou o fk, faz referência a tabela de categorias, aqui eu troco o genre por vídeo, então eu criei uma coluna do tipo id, sendo vídeo, deixando ela como índex, declaro que é o fk que faz referência ao id da tabela de vídeos, veja que eu falo aqui, as duas são únicas, já vamos criar as outras também, então, ctrl j, agora eu vou então criar o nosso genre, tem que ter também atenção nesses nomes pra ficar com ordem alfabética, depois dificulta

**[01:45]** um pouco na hora de você relacionar, então, genre, vídeo, vou copiar aqui, tem esse aqui de migration, e aqui a gente personaliza, o nome da tabela ficou certinho, categoria id, agora é genre id, e tá pronto, errado, aqui é genres, perfeito, e agora vamos ser do nosso Cast Member, crio aqui, eu pego o Cast Member, deixa eu só conferir o nome da tabela Cast Members aqui, Members, beleza, aqui eu coloco a coluna com o nome de Cast Member, Cast Members, perfeito, coluna id, cria fk, Cast Member id, e é isso, as nossas tabelas que fazem os relacionamentos estão ok, relacionamento menos de um menos, e agora já pra destaque, eu vou fazer, ctrl j, php, item, Migrate, só que eu não vou rodar o Migrate, vou dar um flash,

**[03:31]** que ele deleta as tabelas que eu criei de novo, só pra ver se tá tudo certinho, e, voilá, criou certinho, você pode recomprir no MySQL Workbench, pra ver se tá tudo ok, mas acredito que tá tudo certo sim, então é isso aí, e bora pra nossa próxima aula.

---

← [Definindo a estrutura da tabela das imagens do vídeos](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a08-definindo-a-estrutura-da-tabela-das-imagens-do.md) · [Criando os relacionamentos entre as tabelas nos models](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a10-criando-os-relacionamentos-entre-as-tabelas-nos.md) →
