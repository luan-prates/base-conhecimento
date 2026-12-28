---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Começando com o Laravel"
aula: 6
titulo: "Criando e validando a conexão do banco laravel ao banco de dados postgres"
duracao: "03:23"
status: transcrita
conteudo_id: 12877
video_id: "a7f3f978-b5fd-415b-92a3-9d2e96546a46"
temas: []
---

# Criando e validando a conexão do banco laravel ao banco de dados postgres

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Começando com o Laravel](f340-m08-comecando-com-o-laravel.md)

← [Trazendo o core da aplicação para o laravel](../m08-comecando-com-o-laravel/f340-m08-a05-trazendo-o-core-da-aplicacao-para-o-laravel.md) · [Boas vindas](../m09-camada-de-infra-de-planos/f340-m09-a01-boas-vindas.md) →

## Transcrição

**[00:00]** Então agora a gente vai verificar a conexão da nossa aplicação com o banco de dados porque a gente vai precisar dele para fazer esses testes de integração para realmente colocar a mão na massa Então, primeira coisa que a gente dá uma conferida aqui Você vê que o nosso Docker é Compose A gente tem aqui o nosso banco de dados Aqui o Username com Admin e o Password Admin Aqui o nosso PgAdmin O e-mail é este daqui E a senha é Admin Se não tiver um DB Password definido O nosso .env Se não tiver o nosso DB Password Ele vai assumir justamente aquele valor Aqui o nosso DB Password Com Admin também Beleza? Então vem aqui, coloca o nosso e-mail Coloca a nossa senha Admin Tem aqui os nossos servidores Então vou criar um novo servidor para acessar Vou chamar ele de, por exemplo, o Cycle Tanto faz o nome Em conexões, a gente coloca o nome do serviço que está rodando o banco de dados No caso aqui Qual é o nome do serviço que está rodando o nosso banco de dados DB Então, eventualmente, se o seu serviço estiver com outro nome Você coloca ele de acordo com o nome Aqui a gente coloca o nosso usuário Admin A nossa senha Admin Vou falar para ele salvar o Password E é isso Aqui você pode verificar todas as informações Como, por exemplo, Se você tiver um Profile Você pode desabilitar Enfim, salvei Está aí Aqui a gente tem os nossos Databases O nosso Database Admin E agora a gente pode começar as nossas brincadeiras

**[01:42]** Se eu quiser criar aqui um novo Database Chamado, por exemplo, Larvel Posso também Está aí o nosso Database Larvel Enfim, deu certo Veja que aqui conecta com um banco de dados Chamado Larvel E os dados de conexão já estão certos Se quiser conferir Tem aqui no PHP Migrate Tudo certinho Já criou todas as nossas tabelas no nosso banco de dados Posso atualizar aqui para ver O Server, o Cycle, tem aqui o nosso Larvel E aqui a gente tem todas as nossas tabelas Todas bonitinhas E aqui o nosso Larvel Aqui nós temos todos os nossos esquemas Certo?

**[02:32]** Aqui, todas as tabelas bonitinhas Que a gente vai utilizar ao longo da nossa coisa Lembrando que A gente vai utilizar o banco de dados SQLite Para os testes, porque fica mais rápido E, efetivamente, o banco de dados utilizado Por essa aplicação Vai ser justamente o banco de dados Postgres Então, basicamente, o que a gente precisa fazer é isso Veja que bem simples A gente simplesmente conectou o banco Ou seja, criou o banco de dados ali, a tabela O esquema, e simplesmente conectou Essa aplicação Larvel a ele Foi algo realmente simples E algo fundamental para o que a gente precisa Lembrando que Esse projeto aqui, esse setup, ele já tem o SQLite Tudo habilitado, então a gente conseguiu rodar os testes aqui Sem bater no banco de dados Obviamente, eu poderia, sim, conectar meus testes Ao banco de dados Postgres, que é um banco de dados específico Para testes, poderia, mas Aqui já vai atender muito bem Para o que a gente precisa É isso aí, e bora continuar

---

← [Trazendo o core da aplicação para o laravel](../m08-comecando-com-o-laravel/f340-m08-a05-trazendo-o-core-da-aplicacao-para-o-laravel.md) · [Boas vindas](../m09-camada-de-infra-de-planos/f340-m09-a01-boas-vindas.md) →
