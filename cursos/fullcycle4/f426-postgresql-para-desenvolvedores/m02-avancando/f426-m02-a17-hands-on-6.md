---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "PostgreSQL para desenvolvedores"
modulo: "Avançando"
aula: 17
titulo: "Hands On 6"
duracao: "07:04"
status: transcrita
conteudo_id: 18703
video_id: "2f037f35-95eb-437e-91d8-d6c332f7b48e"
temas: []
---

# Hands On 6

[Full Cycle 4.0](../../00-full-cycle-4.md) › [PostgreSQL para desenvolvedores](../f426-postgresql-para-desenvolvedores.md) › [Avançando](f426-m02-avancando.md)

← [Criptografia](../m02-avancando/f426-m02-a16-criptografia.md) · [Conceitos avançados 1](../m02-avancando/f426-m02-a18-conceitos-avancados-1.md) →

## Transcrição

**[00:00]** Bom pessoal, vamos fazer aqui então uma demonstração do princípio de menor privilégio. Eu vou criar uma role restrita e tentar executar um drop aqui para a gente ver como o banco se comporta. Eu vou me logar então primeiro com o usuário que é superuser para a gente ter acesso aqui para fazer essas permissões e criações. Antes de qualquer coisa, vamos criar uma tabela nova. dados sensível tá bom né ela vai ter um ID serial e vai ter um infotext beleza tabela criada agora vamos dar um insert Dado super secreto. Bonitinho.

**[01:12]** Dado super secreto. Beleza, o insert está feito. Então, se a gente der um select, só para a gente ver que está tudo funcionando. Dado sensível. Está aí o dado super secreto. Legal. Então, vamos primeiro criar uma role de aplicação que a gente vai fazer o teste. Então, vamos lá. Create role. Vai ser app user. Usuário de aplicação. Vamos pôr uma senha para eu conseguir logar aqui. Uma senha muito segura a gente vai pôr aqui para fazer o login. Somente para fins didáticos, pessoal. Não vamos colocar senha 234 nas nossas aplicações, por favor.

**[01:58]** Então vamos criar esse usuário. Beleza, o usuário criado. Show. O usuário está criado, a tabela está criada. Agora a gente tem que remover os acessos. de todos os usuários que não são superusers e depois dá os acessos que a gente quer que ele tenha. Então vamos lá, se a gente quer que a aplicação tenha leitura escrita, não tem porque ela conseguir deletar ou remover tabelas e tudo mais. Então, para a gente remover os acessos, a gente vai dar um revokeAllOnAllTables, então revokeAllOnAllTables no esquema public, que é o esquema padrão aqui do Postgres, certo? from public então vamos ver se está certo revoke all or no tables em schema public from public é isso é revoke não é remove né aí eu tô revoke pronto se eu escrever certo que dá certo então é revoke all or no tables em schema public from public então beleza o nosso usuário agora não tem acesso a nada então a gente tem que dar os acessos que ele minimamente precisa para fazer uma consulta.

**[03:11]** Então, a gente vai dar um grant connect, porque ele precisa se conectar no banco de dados. Então, grant connect on database. Eu quero que eles conectem no paguila, que é o que a gente está usando para fazer nossas práticas, para o usuário que eu criei. Então, beleza. Grant. Ele também tem que conseguir usar o schema. Então, a gente vai dar um grant usage on schema. public to App user, certo? Então, tá feito também. Eu quero que ele consiga ler a tabela, então eu tenho que dar um grant select, search, vou fazer de insert também, com dados sensível ao app user. Então, vou lá, tô dando um acesso específico pro usuário nesta tabela.

**[04:05]** Nas outras tabelas ele não vai conseguir fazer, mas na que a gente criou agora, dado sensível, ele vai. E como eu usei serial, eu usei aqui o serial primary key, a gente precisa dar grant de usage na sequência também, né? Então, vamos lá. Grant usage, select on sequence. Dados sensível id set to app. Então tá feitos os grants. Muito bom. Então, agora a gente criou a tabela, removeu os acessos e deu os acessos específicos pra esse usuário.

**[04:53]** Vamos tentar, vamos logar com ele agora e vamos tentar fazer um select nessa tabela aí. Pra logar, vou sair do meu usuário e vou fazer o login dele. Então, psql pra logar com o usuário específico, menos u. Então, é o app user. E como ele só tem acesso direto ao banco Paguila, eu vou logar direto no Paguila. Qual é a senha? A senha super secreta que a gente fez. Beleza. Estamos logados com o usuário novo. Então, vamos direto lá no select. Eu quero dar um select asterisco com dados sensível. Show! O select está funcionando. O login está funcionando. Será que o...

**[05:39]** O meu revoke deu certo. Vamos tentar fazer um comando mais. Um pouco mais, destrutivo aqui. Vamos dar um drop table na dado sensível. Eu espero que não dê certo. E está aí. É necessário ser dono da tabela dado sensível. Eu não consigo dar drop. Porque eu não tenho acesso de drop. Se eu der um grant lá. De drop. Um grant de delete nesse usuário. ele não vai tomar esse erro e o comando vai conseguir ser feito. Você pode ter outro erro, por exemplo, de permission denied, dependendo do que você for fazer. Então, é legal a gente ver que o grant, revoke funciona muito bem pra gente manter a regra de ouro lá da segurança, que é o princípio de menor privilégio, né? Desculpa, o princípio de menor privilégio.

**[06:36]** Então, a gente criou a role, deu as permissões necessárias. tentamos executar o drop table, a gente tomou um erro lá de acesso, que a gente não era dono da tabela, se a gente tivesse tentado, por exemplo, se eu não desse o grant de select, tentasse dar select, teria dado um permission denied, então, desse jeito, o princípio de menor privilégio está implementado. Acho que era isso por essa prática, a gente se vê no próximo vídeo.

---

← [Criptografia](../m02-avancando/f426-m02-a16-criptografia.md) · [Conceitos avançados 1](../m02-avancando/f426-m02-a18-conceitos-avancados-1.md) →
