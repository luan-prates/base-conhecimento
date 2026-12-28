---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "MySQL"
modulo: "Introdução e Conceitos"
aula: 4
titulo: "Tabelas Colunas e Linhas"
duracao: "03:32"
status: transcrita
conteudo_id: 19041
video_id: "f5642bd4-59cf-4034-8620-905e59fbde68"
temas: []
---

# Tabelas Colunas e Linhas

[Full Cycle 4.0](../../00-full-cycle-4.md) › [MySQL](../f427-mysql.md) › [Introdução e Conceitos](f427-m01-introducao-e-conceitos.md)

← [SQL Vs Nosql](../m01-introducao-e-conceitos/f427-m01-a03-sql-vs-nosql.md) · [Pk Primary Key](../m01-introducao-e-conceitos/f427-m01-a05-pk-primary-key.md) →

## Transcrição

**[00:00]** Vou falar agora sobre tabelas, colunas e linhas. Então, quando a gente fala com um banco relacional, esse aqui é a base dele. Então, a gente tem as tabelas, a gente tem as colunas e tem as linhas. Então, a gente tem o banco, então o MySQL é o software, a gente pode ter ali o banco, que é o database, o database eu posso ter vários, então, por exemplo, eu posso ter um database para um projeto A, um database para um projeto B, um database para um projeto C e assim por diante. Aí, dentro de cada database, a gente tem ali dentro várias coisas. São basicamente o principal. A gente tem a tabela, a tabela tem colunas e tem linhas. Obviamente, existem outros fatores também, como triggers, views, procedures, entre outras coisas que a gente vai explorando aqui ao longo do nosso treinamento. Mas, de forma geral, o principal ponto que a gente tem é tabela. Então, a gente persiste os dados em uma tabela. Eu vou abrir aqui um Docs, um Sheets online aqui no meu próprio Google, só para demonstrar como que seria.

**[00:54]** Então, por exemplo, a gente teria o nosso banco, por exemplo, esse aqui. Meu MySQL, por exemplo. Aqui a gente teria o nosso database, seria o nosso database1. No caso, um database pode ter várias tabelas, então, eu poderia considerar aqui sendo o meu próprio database e cada um aqui sendo uma tabela. Então, seria meu database, MySQL, certo? Aí, teria um nome único, sem caracteres especiais, etc. E aqui eu teria minhas tabelas. Minha tabela, eu teria minhas colunas, então, a coluna A, coluna B, coluna C e assim por diante, onde eu armazenaria os dados. E a gente teria as linhas. Então, todas as linhas aqui com os valores persistidos. Ponto principal aqui. Se eu falo que essa coluna A, Então, aqui vai ser para não. Então, a coluna. Minha tabela. Vamos chamar esse cara aqui de ID.

**[01:40]** Esse aqui, meus users. Por exemplo. Minha tabela users. Então, essa aqui seria a coluna ID, Name, E-mail, Password. Obviamente, a gente vai guardar a senha com texto fixo. A gente vai guardar com criptografado. E, para ser um create, add, por hora, apenas aqui, só para representar. Então, seriam as colunas da minha tabela e eu tenho um valor muito bem definido. Então, o Name aqui poderia ser uma string. Então, eu colocaria aqui o Name que eu quisesse. O email, string também. Então, eu colocaria aqui o valor que eu quisesse. O password, a mesma coisa. Se eu tivesse aqui um age. Vou colocar aqui um age. A idade. Isso aqui eu já não poderia colocar uma string. Ele não aceitaria. Seria que seria um valor. Então, aqui, eu colocaria uma idade válida.

**[02:26]** Perceba que ele tem essa restrição também, então, eu não consigo definir, olha, essa coluna ela só vai aceitar valor string, essa coluna só aceita valor inteiro, essa daqui, por exemplo, active, aí no caso, aqui do MySQL, ele trabalha com TINYINT. A gente vai explorar mais esses tipos, Então ele só vai aceitar valor true ou false, no final é 1 ou 0, No caso é um booleano, se eu coloco um true aqui ele vai entender como string, Mas seria 1 para ativo e 0 para inativo, então assim que eu consigo Ter essa tipagem muito bem definida, Porque se eu tentar persistir um registro aqui nessa nossa tabela, Nesse database que tem essa restrição de valor aqui, Eu tentar inserir uma string, ele não aceitaria. Então é assim que um banco relacional trabalha. E eu consigo seguir os dados aqui de forma muito estruturada.

**[03:15]** Isso aqui é muito bom quando você tem um front-end ali e você já Tem um contrato com ele e você sabe exatamente como que vai retornar, Porque o teu banco de dados já está muito bem amarradinho, Já está tudo muito certinho. O tipo de valor que eu devo retornar, Que eu devo trabalhar. Beleza? É isso aí e bora continuar.

---

← [SQL Vs Nosql](../m01-introducao-e-conceitos/f427-m01-a03-sql-vs-nosql.md) · [Pk Primary Key](../m01-introducao-e-conceitos/f427-m01-a05-pk-primary-key.md) →
