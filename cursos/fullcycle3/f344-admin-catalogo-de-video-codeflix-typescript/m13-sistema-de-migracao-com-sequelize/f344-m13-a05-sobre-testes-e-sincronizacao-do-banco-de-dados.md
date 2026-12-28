---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Sistema de migração com Sequelize"
aula: 5
titulo: "Sobre testes e sincronização do banco de dados com migrações"
duracao: "06:48"
status: transcrita
conteudo_id: 11803
video_id: "f685d9ff-8fd9-4320-bc4a-b93df652b16c"
temas: []
---

# Sobre testes e sincronização do banco de dados com migrações

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Sistema de migração com Sequelize](f344-m13-sistema-de-migracao-com-sequelize.md)

← [Sobre testes em migrações](../m13-sistema-de-migracao-com-sequelize/f344-m13-a04-sobre-testes-em-migracoes.md) · [Desafio - Endpoints de Categoria e Cast Member](../m13-sistema-de-migracao-com-sequelize/f344-m13-a06-desafio-endpoints-de-categoria-e-cast-member.md) →

## Transcrição

**[00:00]** Salve, data, beleza? Continua a nossa saga aqui no nosso CodeFlix, nossa admin do catálogo. Uma vez, então, terminada essa parte de migrações, nós vamos discutir um assunto muito importante nessa aula, que é como validar, de fato, a nossa aplicação com os testes ali com o banco de dados que vai ser formado pelas migrações. Porque, em produção, o que vai valer são as migrações. Aqueles testes que nós estamos fazendo ali de integração e de end-to-end estão utilizando aquela base ali do SQLite que ele joga lá todo o banco de dados de uma vez. Mas aí a gente acaba criando dois caminhos da forma que está no momento, porque não tem garantia, de fato, se as migrações estão certinhas ali e tal, de acordo com as minhas regras de negócio.

**[00:56]** E como a gente faria para poder conciliar? Essa é a questão. Então, vamos aqui para o VS Code para a gente poder discutir algumas coisas. Primeiro ponto. Determinadas bibliotecas, determinados ORMs, eles conseguem fazer uma validação de sincronização do esquema do banco. Então, por exemplo, uma forma interessante da gente trabalhar seria eu pego, via teste, rodo as migrações. Beleza.

**[01:43]** Aí eu rodo a parte de validar a sincronização. Normalmente esse comando aqui, ele vai dar um OK quando ele vê que não há diferença nenhuma. Então, se eu rodar esse teste com esse tipo de LIB, eu sei que as minhas entidades ali que vão ser carregadas automaticamente nos testes para o banco estão totalmente OK. Então, os meus testes de integração, meus testes end-to-end, podem rodar carregados diretamente. Mas o caso do SQLizing e de outras LIBs também não é esse. Ele não tem esse comando aqui para poder validar.

**[02:30]** Você vai até encontrar LIBs na comunidade do SQLizing que colocam isso, mas essas LIBs não são devidamente confiáveis, porque depende muito do tipo de dado que você está armazenando no banco. Então, a gente tem tipo inteiro, double, varchar lá no banco de dados, essas LIBs normalmente não vão garantir todos os campos. Então, se você rodar com elas, o processo aqui está correndo o risco de... Pelo menos já seria uma ajuda. Mas como seria então o caminho para que a gente tenha confiança que eu estou rodando os meus testes de integração end-to-end, mas não está discrepante ali com as minhas migrações?

**[03:21]** Como que eu consigo garantir a integridade, a consistência disso? Nós podemos criar um teste em que eu vou gerar o esquema do banco via os models mesmo do banco de dados. Nesse teste, vamos colocar assim, teste de validação do esquema. Então, a primeira coisa, eu vou gerar esse esquema com os models e aí eu vou gerar um outro esquema que tem que ser com um banco de dados com outro nome, via migrações.

**[04:12]** O Pilot está entendendo a ideia que eu vou explicar, ele está antecipando. Aí, bancos de dados vão acabar tendo comandos para a gente poder fazer um dump do banco, eu consigo gerar o SQL, que seria o backup. Então, gero um dump do esquema 1 e esquema 2, que são esses dois aqui de cima. E aí eu faço a comparação. A gente tem ferramentas de Linux ou qualquer outra coisa, eu faço ali a comparação de dois conteúdos de texto para ver se eles têm alguma diferença.

**[05:02]** E o que a gente espera é que eles sejam realmente idênticos. E esse teste, ele já valida para mim esse cenário, porque no momento que eu vou dar esse teste, se está tudo ok, eu tenho confiança lá que os meus testes de integração end-to-end que estão jogando o banco automaticamente com os models está consistente com as minhas migrações. Então, esse teste aqui também, eu vou deixar ele como um extra para a gente poder cuidar, porque a gente tem outros assuntos aqui a cuidar no curso, senão a gente fica fazendo essas otimizações, como aquela de ficar criando vários bancos de dados. Mas eu já dei aqui justamente a ideia do que a gente faz, que é isso aqui.

**[05:47]** Evita que a gente fique usando as migrações nos testes, porque seria bem lento, porque a cada teste... Vamos supor que aqui você teria poucas migrações, mas à medida que você vai evoluindo a sua aplicação, você vai ter 50 migrações, 100 migrações. Imagina a cada teste você ter que rodar todas e depois desfazer todas. Até que desfazer, você poderia fazer um comando só lá para poder fazer um drop table, mas não seria nada efetivo. Então, essa ideia aqui com essa execução é uma forma de resolver, a gente tem N outras formas, mas é uma forma bem eficiente, porque eu concentrei tudo num teste só, mas ele tem que ser rodado exatamente no MySQL, que é o banco de produção.

**[06:38]** Ficou de bola, pessoal. Então, essa dica vai ficar como a nossa reflexão aqui. Vamos evoluindo para outros assuntos aqui do curso. É isso aí. E até a próxima.

---

← [Sobre testes em migrações](../m13-sistema-de-migracao-com-sequelize/f344-m13-a04-sobre-testes-em-migracoes.md) · [Desafio - Endpoints de Categoria e Cast Member](../m13-sistema-de-migracao-com-sequelize/f344-m13-a06-desafio-endpoints-de-categoria-e-cast-member.md) →
