---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "MySQL"
modulo: "Introdução e Conceitos"
aula: 5
titulo: "Pk Primary Key"
duracao: "01:52"
status: transcrita
conteudo_id: 19042
video_id: "ec86e24d-6002-46aa-ab64-b7294fecc0b2"
temas: []
---

# Pk Primary Key

[Full Cycle 4.0](../../00-full-cycle-4.md) › [MySQL](../f427-mysql.md) › [Introdução e Conceitos](f427-m01-introducao-e-conceitos.md)

← [Tabelas Colunas e Linhas](../m01-introducao-e-conceitos/f427-m01-a04-tabelas-colunas-e-linhas.md) · [Fk Foreign Key](../m01-introducao-e-conceitos/f427-m01-a06-fk-foreign-key.md) →

## Transcrição

**[00:00]** Um conceito muito importante também que existe em um banco de dados relacional, justamente no MySQL também, é o conceito de Primary Key, que é a nossa chave primária. Qual que é o conceito dela? Primary Key, ela é um identificador único, então para cada registro que a gente tiver aqui, que seria o dado em si que eu estou armazenando, e a gente vai fazer o storage dele, então ele tem que ser único, então começa por aí, a nossa Primary Key. Normalmente, não sempre, é o ID. Então, às vezes você pode ter o ID, você pode ter uma outra coluna para você ter a Primary Key aqui, você pode ter duas Primary Keys sem problema. Esse valor não pode ser nulo e ele tem que ser único. Então, se eu tenho aqui esse primeiro registro com 1, deixa eu copiar aqui só para... Então, meu segundo registro aqui, ele tem que ser 2, porque se ele for igual, ele não é consistente.

**[00:56]** Normalmente também, o que acontece muito? Quando você cria uma tabela chamada, por exemplo, users, você já deixa essa tabela... com auto incremento, o próprio SGBD já vai fazer isso então por exemplo inserir um registro agora 2, o próximo registro que eu inserir, ele coloca 3 e assim por diante, ele consegue colocar um valor único aqui para você de forma incremental, e o próprio SGBD, no caso o próprio MySQL, já vai fazer isso de forma muito bem feita, então perceba que isso aqui me dá mais consistência porque eu consigo saber que existe um valor único nessa tabela que vai me permitir identificar esse registro depois. Então, por exemplo, se você falar, traz para mim o usuário de ID 3. Então, eu sei exatamente quem é esse usuário de ID 3, porque a gente tem a coluna ID, cujo valor dela é 3. Então, com essa informação, a gente consegue ter esse retorno. Então, toda tabela precisa ter uma Primary Key. Beleza?

---

← [Tabelas Colunas e Linhas](../m01-introducao-e-conceitos/f427-m01-a04-tabelas-colunas-e-linhas.md) · [Fk Foreign Key](../m01-introducao-e-conceitos/f427-m01-a06-fk-foreign-key.md) →
