---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "MySQL"
modulo: "Introdução e Conceitos"
aula: 3
titulo: "SQL Vs Nosql"
duracao: "03:50"
status: transcrita
conteudo_id: 19040
video_id: "49093a8d-ea17-46e6-8820-270843ad31c9"
temas: []
---

# SQL Vs Nosql

[Full Cycle 4.0](../../00-full-cycle-4.md) › [MySQL](../f427-mysql.md) › [Introdução e Conceitos](f427-m01-introducao-e-conceitos.md)

← [O Que É Sgbd](../m01-introducao-e-conceitos/f427-m01-a02-o-que-e-sgbd.md) · [Tabelas Colunas e Linhas](../m01-introducao-e-conceitos/f427-m01-a04-tabelas-colunas-e-linhas.md) →

## Transcrição

**[00:00]** Essas primeiras aulas vão ser um pouco mais teóricas, só para a gente entender os conceitos aqui, mas conforme a gente progredir nos próximos capítulos, a gente vai ter um pouquinho mais de hands-on, mais mão na massa, beleza? Então, seguindo aqui agora, o que a gente vai entender de forma bem direta? SQL versus NoSQL. Então, basicamente, o MySQL é SQL. SQL significa que ele é um banco estruturado, relacional. Então, logo, os dados nele são... de forma muito consistente, a gente lida de forma muito consistente, com tipagens definidas. Então, eu vou falar mais à frente sobre tipos. Então, a gente tem tipos, a gente tem estrutura, a gente tem relacionamentos. Então, o SQL é bem nessa linha. Então, por exemplo, a gente vai trabalhar com tabelas, a gente vai conectar entre elas, a gente vai trabalhar com os dados de forma muito consistente.

**[00:50]** Ele é muito utilizado, por exemplo, em RPs, sistemas bancários, e-commerce, sistemas onde você precisa ter uma consistência muito grande dos dados, o relacionamento dos dados muito grande. Eu não posso ter um dado numa tabela, na tabela A, que depende de uma tabela B. E esse dado não existe na tabela D. Ou seja, a gente tem que ter uma consistência. Para o momento que eu for recuperar esses dados. Eles chegarem para mim de forma muito consistente. O NoSQL já segue uma linha um pouquinho diferente. Porque a gente trabalha com documentos. Então você tem um documento e ele é um pouco mais flexível. No sentido de, se eu for relacionar documentos diferentes. Eu não preciso necessariamente ter um documento A, e ter um documento B e conseguir relacionar os dois. Não preciso. Eu posso seguir de forma muito menos estruturada. Diferente do SQL. Em um banco relacional, a gente precisa seguir os dados de forma muito estruturada.

**[01:37]** Então, por exemplo, a tabela A. E essa tabela tem as colunas com o tipo certinho. Então, eu preciso seguir exatamente aquilo que está naquela tabela. Já um banco NoSQL, não. Eu já tenho mais liberdade. Então, eu não tenho uma tipagem. Tem a coluna e só aceita esse tipo. Não, você tem liberdade. Você pode colocar um documento, colocar um documento dentro de outro. Então, normalmente, de forma geral, o NoSQL é utilizado mais para grandes volumes. Porque você não faz uma checagem muito grande no momento de persistir um dado. E os dados podem ser mais variados. Então você utiliza muito, por exemplo, para armazenar logs. Armazenar logs é excelente, porque logs normalmente você não tem uma estrutura fixa. Então você tem uma rede de JSON ali, você tem um JSON com vários dados, que esses dados podem variar, podem vir de uma forma. Porque como é log, você... É log. Você tem ali um output e esse output pode vir muito variado.

**[02:30]** Então o NoSQL normalmente... ou se eu digo aqui, você tem o Mongo, tem outros bancos também, você pode utilizar justamente para armazenar esse tipo de dado. Já o SQL, no caso do MySQL, Postgres, enfim, Tem que ser com os dados muito mais estruturados, Então você tem uma dinâmica muito mais fixa. Isso te dá muito mais consistência no final. Não existe melhor ou pior, Depende muito do cenário, depende muito do tipo de sistema, Do tipo de consistência que você precisa. De forma geral, Eu posso dizer que hoje mais ou menos 80% Dos meus projetos todos rodam com o banco relacional, Por conta dessa consistência, por conta da experiência, Por conta dele entregar aquilo que eu preciso naquele projeto e atende muito bem.

**[03:18]** Então você vai ter que validar muito antes de tomar uma decisão, Que é uma decisão talvez a mais importante, O banco, quando você pensa em um projeto, Quando você pensa porque entra o fator de custos, entra fatores de escala. Então, você tem que pensar bem em qual vai seguir. E depende muito do tipo de dado que você vai trabalhar. Beleza? Então, dado esse cenário, Aqui é um overview da diferença entre um banco SQL e um NoSQL.

---

← [O Que É Sgbd](../m01-introducao-e-conceitos/f427-m01-a02-o-que-e-sgbd.md) · [Tabelas Colunas e Linhas](../m01-introducao-e-conceitos/f427-m01-a04-tabelas-colunas-e-linhas.md) →
