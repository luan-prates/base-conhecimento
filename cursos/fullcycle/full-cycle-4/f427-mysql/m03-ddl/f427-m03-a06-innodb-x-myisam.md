---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "MySQL"
modulo: "DDL"
aula: 6
titulo: "InnoDB X MyISAM"
duracao: "02:25"
status: transcrita
conteudo_id: 19056
video_id: "f7d77a0a-e192-4a78-818a-3904e57369f0"
temas: []
---

# InnoDB X MyISAM

[Full Cycle 4.0](../../00-full-cycle-4.md) › [MySQL](../f427-mysql.md) › [DDL](f427-m03-ddl.md)

← [Escolhendo Os Tipos Corretos](../m03-ddl/f427-m03-a05-escolhendo-os-tipos-corretos.md) · [MyISAM na Prática](../m03-ddl/f427-m03-a07-myisam-na-pratica.md) →

## Transcrição

**[00:00]** Quando a gente fala de MySQL, nós temos hoje praticamente dois motores de armazenamento existentes, dois engines de armazenamento, que é o InnoDB, que é o padrão, o recomendado e o mais utilizado, e você tem o MyISAM, acho que é assim mesmo que pronuncia. Esse caso aqui, esse segundo, normalmente é utilizado para bancos legados. A vantagem dele, porque ele é mais rápido, então você tem uma leitura, ele é bem mais rápido, quando você tem uma carga de leitura muito grande. Para a persistência de dados, ele não faz algumas constraints, ou seja, alguns valores que a gente colocou ali para cima, ele simplesmente não aceita. Então, por exemplo, a questão de foreign key com o modelo MyISAM, ele simplesmente ignora, ele não aceita, não suporta.

**[00:52]** Tem uma questão que a gente vai ver mais para frente, que é a questão de commit rollback. Então, imagina, você está fazendo uma série de inserts, updates, etc. São coisas bem... correlacionadas e eventualmente alguma falha no meio do caminho por qualquer motivo. Então, no MySQL, a gente pode, por exemplo, num banco SQL, fazer um rollback. Então, se deu tudo certo, você faz o commit, você faz ali o início, se deu tudo certo, todas aquelas operações, você faz o commit, e se eventualmente alguma falhou, você consegue fazer um rollback e nada é persistido. Isso é bem importante para você ter consistência dos dados, que é justamente aquele ponto do acid. Então, você tem uma consistência dos dados, que é algo muito importante. Nesse modelo aqui, você não tem isso. Então tem que tomar bastante cuidado com esse ponto também. Então ele não realiza nenhum bloqueio a nível de linha.

**[01:41]** Então quando você inserir um valor, enfim. Já o InnoDB não. O InnoDB, ele garante, ele faz essas instruções. Como ele faz essas instruções, ou seja, ele tem essas nossas constraints muito mais validadas, no sentido dele... garante muito mais a consistência, a inserção dos dados, obviamente, tanto a inserção quanto o update, até mesmo a leitura, ele é um pouquinho mais lento, mas ele garante muito mais a integridade, que no final, quando você utiliza um banco relacional, um SQL, é isso que você busca. Então, por isso, o InnoDB é um modelo de mercado. Então, menos este modelo e mais esse modelo.

---

← [Escolhendo Os Tipos Corretos](../m03-ddl/f427-m03-a05-escolhendo-os-tipos-corretos.md) · [MyISAM na Prática](../m03-ddl/f427-m03-a07-myisam-na-pratica.md) →
