---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "MySQL"
modulo: "DDL"
aula: 1
titulo: "DDL vs DML"
duracao: "02:13"
status: transcrita
conteudo_id: 19051
video_id: "79be4f70-d460-4793-8f4e-054ce37b98ce"
temas: []
---

# DDL vs DML

[Full Cycle 4.0](../../00-full-cycle-4.md) › [MySQL](../f427-mysql.md) › [DDL](f427-m03-ddl.md)

← [Acessando o Mysql com Workbanch Dbeaver e Phpmyadmin](../m02-hands-on/f427-m02-a03-acessando-o-mysql-com-workbanch-dbeaver-e.md) · [DDL Criando Databases e Tabelas](../m03-ddl/f427-m03-a02-ddl-criando-databases-e-tabelas.md) →

## Transcrição

**[00:00]** Então agora nesse capítulo, nesse módulo, nós vamos aprender algo bem prático, que é diretamente falar sobre DDL e DML. Então o que significa isso? Primeiramente começando pelo DDL. O nome técnico é Data Definition Language, que nada mais é do que comandos que definem a estrutura do banco. Ou seja, quando você quer criar uma tabela, alterar uma tabela, alterar a estrutura dela, remover essa tabela, alterar a estrutura dela, não necessariamente a gente mexe nos dados, então é questão da estrutural, o esqueleto das nossas tabelas. Então para isso a gente tem o DDL. É muito comum você ter arquivos .SQL e as Migrations também, que definem essa estrutura do teu banco e ele anda junto com o teu projeto.

**[00:48]** Então você versiona isso para manter todo esse histórico, seja utilizando o DDL puro, que é o próprio SQL, ou... próprio arquivo de migrations, que você vai carregando junto com o teu projeto e versionando todo o histórico de alteração, seja criação de novas tabelas, alteração, mudando de tipo e etc. E a gente tem também o DML, que nada mais é do que Data Manipulation Language, que ao contrário do DDL, que é a estrutura, o DML a gente trabalha com dados. Então quando você insere um registro, quando você faz a leitura, quando você atualiza, quando você remove. E normalmente a forma mais comum de lidar com esses dados é através de uma linguagem de programação. Não importa qual linguagem é. Então você tem uma linguagem de programação, você faz a leitura dos registros do banco, você faz a inserção de novos registros, você faz a alteração. Então aqui a gente tem o DML.

**[01:45]** Então a gente tem o DDL que define a estrutura, o esqueleto da tabela, toda alteração dela, tanto alteração quanto remoção e etc. E você tem o DML, que é justamente a opção onde você altera os dados, os dados dentro daquela tabela. Então um é para definir estrutura, o outro é o tipo de dado que é persistido, alterado, removido e etc.

---

← [Acessando o Mysql com Workbanch Dbeaver e Phpmyadmin](../m02-hands-on/f427-m02-a03-acessando-o-mysql-com-workbanch-dbeaver-e.md) · [DDL Criando Databases e Tabelas](../m03-ddl/f427-m03-a02-ddl-criando-databases-e-tabelas.md) →
