---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Video - API"
aula: 5
titulo: "Acertando todas migrations do projeto"
duracao: "10:08"
status: transcrita
conteudo_id: 12163
video_id: "e7e981d0-a58f-4e2a-bffc-40b050b91597"
temas: []
---

# Acertando todas migrations do projeto

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Video - API](f344-m24-video-api.md)

← [Registrando ApplicationService](../m24-video-api/f344-m24-a04-registrando-applicationservice.md) · [Acessando endpoint de criação de video](../m24-video-api/f344-m24-a06-acessando-endpoint-de-criacao-de-video.md) →

## Transcrição

**[00:00]** Salve das belezas, continuem sabendo que o nosso CodeFreak está assistindo o catálogo. Agora, vamos concentrar em ter um banco de dados completo, que a gente já tem todos os dados da nossa aplicação. Então, eu quero configurar, deixar tudo prontinho de migrations, porque a gente vai usar bastante o MySQL para poder brincar, principalmente com o endpoint do vídeo. Então, eu já fiz alguns ajustes aqui na minha aplicação. Não tinha criado as migrações para o gênero, e do vídeo também não. De castmember e categoria, sim. Então, vamos só repassar aqui e ver ali o comando que foi executado. Aqui na parte de SQLite, tem migrations, vou ter uma tabela para poder levantar a tabela de gênero.

**[00:55]** A tabela de gênero vai ter ali o johnid, que é o UID, o nome, o executive created at, e tem o dal, se eu quiser reverter, exclua a tabela. E a tabela pivô, que vai ter o johnid, categoria id, são ambos chaves primárias e chaves estrangeiras. Então, a gente acrescenta aqui esse add constraint, que vai criar ali o índice da chave estrangeira. Acho que isso aqui eu não tinha passado no curso, né? Mas apenas vai refletir lá no SQL. Eu passo ali quais são os fields dessa chave. O tipo dela é for each key, porque eu poderia criar uma chave única, por exemplo, também.

**[01:40]** Aí tem o nome dela. Estou criando com esse próprio nome aqui. Aí ela vai se referenciar ao johnid da tabela de gêneros. Então, na verdade, o que eu estou falando aqui, que esse campo vai ficar ligado com o da tabela de gêneros. A mesma coisa com o de categoria. Aí tem as duas restrições, que são as duas ações que podem acontecer no momento de fazer a exclusão ou atualização. Eu posso querer tomar alguma ação com o restrict, lembrando aí o SQL básico, se eu tentar fazer um delete from johnid é igual a XPTO, se tiver alguma coisa nessa tabela pivot que tenha o id do gênero XPTO, ele vai não permitir a exclusão.

**[02:42]** Teria que excluir os relacionados para depois excluir o registro mestre. E aqui a gente acaba fazendo um drop. Na verdade, até uma coisa que eu poderia acrescentar aqui é para poder remover as duas constraints. Colocar aqui. Na verdade, eu tenho que remover duas. Essa e a de categoria também. Tudo que a gente desfaz, posso desfazer aqui. E aí eu tenho que, primeiro, é o processo contrário. Se eu estou colocando a criação das chaves por último, eu tenho que excluir elas primeiro para poder fazer o processo corretamente.

**[03:37]** Então, a gente tem agora o vídeo. O vídeo vai ter mais tabelas. Então, vamos pegar aqui a tabela do vídeo. Aí tem o video.id e o title, que é uma string que vai virar um bachar 255. O description não tem limite. Todo mundo aqui é requerido. Aí tem o rating, que eu posso pegar do enum os valores quando já estivemos formando um enum. Então, vai ter o L10, L12, por aí vai. Então, já fica a faixa de valores ali. O isOpened, que é boolean. O isPublished, que é boolean também. E a data de criação. Aí vem as tabelas pivôs, que é a mesma história lá do gênero. A gente vai criar os dois índices.

**[04:24]** Vamos até criar aqui o desfazer dos dois também, que isso aqui eu esqueci de acrescentar. Então, aqui no gênero a mesma coisa. RemoveConstraint. Tem um detalhe até que eu acrescentei aqui, que o nome da chave é global no contexto do banco. Então, eu coloquei o genreId nesse aqui de cima, não foi?

**[05:09]** Coloquei aqui o genreId. Lá não poderia ter colocado. Na verdade, até poderia fazer aqui algo diferente. Colocando o prefixo também seria até melhor. Colocar o prefixo assim, coloco o prefixo aqui e o prefixo aqui. Eu tenho que tomar cuidado na hora de fazer a exclusão, que eu passo o table e depois o nome. Então, aqui fica o prefixo e aqui fica o prefixo. Aqui na hora da categoria eu estou colocando o prefixo da tabela. Aqui também eu estou colocando o prefixo, fiz a remoção. Então, aqui também estou com o prefixo, só para fazer a remoção dos dois índices.

**[06:02]** Aí o Audio, Vídeo e Mídia, que é a tabela nova que a gente tem. Aqui tem o UID, o nome do arquivo, vou achar 255, HallLocation 255, o EndedLocation, que eu tenho que até corrigir isso aqui. O allow, no, tem que ser true. E aqui eu passo o enum com os status, tem o Completed, o Failed e tudo mais. Aí tem o relacionamento aqui com o vídeo, que eu tenho que adicionar a chave, na verdade o índice da chave estrangeira, e aqui já estava a remoção que a gente tinha acrescentado. O Audio, Vídeo e Mídia, a mesma coisa. Agora ficou bem pequeno aqui, essa configuração de abas do VS Code.

**[06:51]** Então, tem o relacionamento ali, a mesma história. Aqui não tem um campo facultativo, aí tem o VideoRelatedField ali, show de bola. Vamos fazer aqui o seguinte, eu já tinha rodado antes o Migrate TS Up, ele executou tudo bonitinho ali. Como a gente fez essas mudanças para poder fazer a correção, vamos até usar aqui o VS Code para poder abrir o banco de dados. Eu posso fazer o Remote Explorer, esse aqui é o DB, fazer uma test em Window, que eu posso entrar lá no terminal mais fácil. Então, vamos fazer, msql-root-proot, show databases, para poder pegar corretamente aqui a tabela.

**[07:45]** Então, faço o use nela. Não, não precisa de use, eu quero fazer um drop nela. Aí, faço um create database. Beleza. Então, agora, uma vez que a gente fez todas essas adaptações, vamos rodar o up. Pronto, aplicado. Nós temos dez migrações. E se formos olhar em relação à modelagem de domínio, são quatro agregados. Eu posso fazer o Dow aqui para ver se o Dow vai funcionar corretamente ou se vai quebrar alguma coisa. Ele quebrou aqui na hora de reverter.

**[08:33]** O imageMedia aqui. Aqui está errado o nome. É bom executar um Dow, você pode até fazer um teste para isso. Deixa ele terminar de executar. E, na verdade, aqui ele só reverte a última. Eu tenho que passar aqui a opção, o do pro dash, menos, menos, true, eu acho que é, zero. O audio, vídeo, mídias também está com erro. Então, aqui vai ser a chave e aqui o nome da chave correta.

**[09:23]** Então, vamos lá. Aí, fez o Dow. Ele tinha revertido uma migração, eram dez, então restou apenas nove. E aí a gente faz o up de novo. Se tiver que ajustar alguma coisa no meio das aulas porque algum dado não ficou coerente com o SQLite, a gente acaba ajustando. Pronto. Então, estamos com todas as migrações do nosso projeto declaradas, funcionando. Então, nós vamos brincar bastante com o MySQL para poder testar o vídeo e tudo mais. A gente vai brincar muito com o api.http aqui. Então, pessoal, vamos continuar na nossa saga. É isso aí e até a próxima.

---

← [Registrando ApplicationService](../m24-video-api/f344-m24-a04-registrando-applicationservice.md) · [Acessando endpoint de criação de video](../m24-video-api/f344-m24-a06-acessando-endpoint-de-criacao-de-video.md) →
