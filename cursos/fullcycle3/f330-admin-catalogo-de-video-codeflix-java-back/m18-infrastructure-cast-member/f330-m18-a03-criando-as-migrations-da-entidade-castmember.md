---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Infrastructure cast-member"
aula: 3
titulo: "Criando as migrations da entidade castmember"
duracao: "03:13"
status: transcrita
conteudo_id: 9110
video_id: "68652739-eed4-442f-8fb6-05d630ad12fa"
temas: []
---

# Criando as migrations da entidade castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Infrastructure cast-member](f330-m18-infrastructure-cast-member.md)

← [Criando a entidade jpa de castmember](../m18-infrastructure-cast-member/f330-m18-a02-criando-a-entidade-jpa-de-castmember.md) · [Criando o jpa repository de castmember](../m18-infrastructure-cast-member/f330-m18-a04-criando-o-jpa-repository-de-castmember.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai criar as migrations, ou seja, os MySQL statements para a nossa entidade de CastMember, o nosso agregado de CastMember. Então, bora lá! InfrastructureSearchMainJavaResources, DBMigration. A gente já tem aqui alguns, eu vou copiar e colar o do Genre, e só renomear aqui para V3, e CastMember, legal. Essa tabela de baixo aqui a gente não vai precisar, a de cima é CastMembers, ID, Name, legal. Vou duplicar o do Name e renomear para Type, vou apagar o Active, vou apagar o DeletedJet, e apagar essa última vírgula aqui para não quebrar.

**[00:55]** O Type, ele está como 255, a gente pode deixar 255 ou utilizar um número específico. Então, por exemplo, o enum com mais caracteres é o Diretor, que tem 1, 2, 3, 4, 5, 6, 7, 8. 8 membros. Se a gente fizer então aqui uma quantidade padaria, 8 vezes 2, 3, 4, 4, 32. Então, vamos colocar aqui 32 caracteres para dar uma margem de gordura, para caber uma palavra grande, mas que nem é tão grande assim, a gente ainda controle. Acredito que vai dar bom, se você quiser você pode deixar 255 mesmo, também não teria muito problema, é mais uma constraint mesmo. Então, beleza, agora a gente tem que criar o Holdback, o script de Holdback. CastMember, que vai ser basicamente deletar aqui o CastMembers.

**[02:05]** Bacana. Então, vamos ver, vamos certificar de que o Docker está rodando. Bacana, está rodando. Agora a gente vai então rodar o nosso comandinho, FlywayInfo primeiro, para ver como é que está o banco. Beleza, ele detectou que tem dois caras aqui que já foram instalados com sucesso e tem um pendente. Então, FlywayMigrate. Boa. Agora vamos executar o FlywayInfo de novo. Excelente, os três estão migrados. Se a gente vier aqui no banco, eu estou usando o DataGrip, mas você pode usar o WorkBank que você quiser, ou via comand no próprio Bash. Eu vou refrescar aqui e a gente já tem a nossa tabelinha de CastMember aqui, bonitinho, e o Migration aqui. Então é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Criando a entidade jpa de castmember](../m18-infrastructure-cast-member/f330-m18-a02-criando-a-entidade-jpa-de-castmember.md) · [Criando o jpa repository de castmember](../m18-infrastructure-cast-member/f330-m18-a04-criando-o-jpa-repository-de-castmember.md) →
