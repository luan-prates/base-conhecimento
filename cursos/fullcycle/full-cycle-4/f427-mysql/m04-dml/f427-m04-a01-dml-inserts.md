---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "MySQL"
modulo: "DML"
aula: 1
titulo: "DML (inserts)"
duracao: "05:20"
status: transcrita
conteudo_id: 19058
video_id: "72d9d217-7f8a-44b0-b299-e22bf0845695"
temas: []
---

# DML (inserts)

[Full Cycle 4.0](../../00-full-cycle-4.md) › [MySQL](../f427-mysql.md) › [DML](f427-m04-dml.md)

← [MyISAM na Prática](../m03-ddl/f427-m03-a07-myisam-na-pratica.md) · [Select](../m04-dml/f427-m04-a02-select.md) →

## Transcrição

**[00:00]** Então a partir de agora nós vamos falar sobre DML, que nada mais é do que Data Manipulation Language, ou seja, linguagem de manipulação de dados. Então agora nós não vamos mexer mais na estrutura das nossas tabelas. A gente vai efetivamente trabalhar com os dados que estão persistidos dentro dela, seja inserir, selecionar, editar, deletar e etc. Então justamente isso nós vamos fazer a partir de agora. Para o nosso exemplo aqui, eu vou ter uma tabela chamada customers, essa tabela vai ter uma coluna id, ela vai ser a nossa primary key, ela vai ser autoincremento, eu não vou me preocupar com ela, então eu vou deixar o próprio SQL aqui, o motor dele, fazer o autoincremento desse valor, sendo 1, 2, 3, assim por diante.

**[00:46]** Vamos ter a coluna name, do tipo varchar, not null, então é obrigado a transformar esse valor. O email, ele também é varchar, not null, porém ele é único, então não posso ter dois customers com o mesmo email. Telefone, documento, documento eu também defini como único. Varchar, para ser 20 caracteres aqui, poderia ser mais ou menos, poderia ser int. Int tem alguns riscos quando se trata de documento, porque se tiver zero esquerda pode dar problema ali, que ele tranca esse valor, faz um trunk desse valor. Status, para ser ativo, inativo ou bloqueado. O default é inativo, então quando eu crio um customer por padrão ele está inativado. E para ativar você poderia mandar um e -mail de ativação, enfim. E aquelas colunas de auditoria, que é o createArt, que é quando esse registro foi criado, ele é preenchido automaticamente com o timestamp default, do período que foi persistido esse registro e o updateArt, que é o mesmo critério.

**[01:41]** Também há timestamps e sempre que o registro for alterado, ou seja, update, eu vou automaticamente pegar o timestamp atual e deixar esse valor auditado. Então basicamente essa é a estrutura que a gente vai precisar. para trabalhar com DML. Então de forma bem prática aqui, o que a gente vai fazer? Vamos fazer um insert. Como que é um insert? Antes disso, de fazer o nosso insert, deixa eu criar esse carinha aqui. Para criá -lo aqui eu vou fazer diretamente aqui no meu workbench, obviamente você pode utilizar o php -medmin, você pode fazer pelo mysql, sei lá, enfim, tem n formas e eu já mostrei isso em aulas anteriores. Beleza? Então eu tenho aqui meu... full cycle store, pode ser este, pode ser qualquer outro, tanto faz, copiar aqui, estrutura, para criar a nossa tabela customers, ela não existe ainda, se existir vai dar problema, já existe aqui, deixa eu deletar ela aqui para não ter problema, aqui vai dar um drop table, beleza, fechar aqui, e vamos criar aqui o nosso table customers, criar ela do zero, está falando aqui que o nosso database não foi selecionado, faltou use aqui no nosso use full cycle store, Beleza. Então roda aqui agora. Rodou os dois. Então deu um use nele.

**[03:09]** Criou a nossa tabela. Se eu atualizo aqui. Vai ter o nosso customer. Já com essa nova estrutura. E é exatamente isso que eu preciso para trabalhar. Então voltando aqui para o nosso insert. Basicamente então para mim seria um registro. É muito simples. Então faço um insert. Tanto faz se for maiúsculo ou minúsculo. Mas é uma convenção que fica melhor. Maiúsculo. Início. O nome da nossa tabela. Customers. Customers. E aqui eu vou falar quais colunas eu vou persistir. Eu não preciso colocar o ID, porque lá eu tenho incremento. Então, name, e-mail, documento e status. Create date, update date eu também não preciso. Obviamente eu poderia, mas está ok. Então, o SQL aqui que ele completa para mim já está ok. Então, o nome de Android, e-mail de Android. Beleza, aqui está ótimo. Então, vem o telefone, o documento e o status. Perfeito.

**[03:55]** Então, basicamente é assim que a gente insere. Então, aqui para o valor de name eu estou colocando esse nome. Para o valor de e-mail eu estou colocando esse valor aqui. Valor de telefone este, documento este, status este. Simples assim. Se eu vir aqui agora, vem aqui, já persistiu esse valor. Daqui a pouco eu mostro como faz o select. Se eu quiser persistir mais de um valor, o que eu posso fazer? Vou deletar aqui, deixa eu ver se ele completa para mim. Só agora aqui, eu vou colocar um. Ver se ele completa, James Smith. Ver se ele completa mais. Então assim eu consigo, por exemplo, persistir vários valores. Então eu não preciso persistir apenas um como foi o exemplo anterior. Deixa eu deixar ele até aqui para ficar registrado e organizadinho.

**[04:45]** Então aqui eu simplesmente coloco uma vírgula e consigo fazer um insert múltiplo, onde eu insiro vários valores de uma vez. Assim é até mais efetivo. E aqui eu estou até mudando o status deles, vejo que o status de um era o default, foi ativo, o outro eu estou colocando nativo. Se eu não colocar nada, obviamente ele vai assumir o valor default, então eu não precisaria necessariamente colocar o status. Ele já assumiu o valor default, sem problema, mas aqui eu estou fazendo para ficar bem explícito. E aqui só para demonstrar que eu consigo fazer um insert múltiplo, bem simples. Então estou inserindo um novo registro nessa tabela.

---

← [MyISAM na Prática](../m03-ddl/f427-m03-a07-myisam-na-pratica.md) · [Select](../m04-dml/f427-m04-a02-select.md) →
