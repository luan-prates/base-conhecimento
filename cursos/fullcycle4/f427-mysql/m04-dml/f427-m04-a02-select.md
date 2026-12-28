---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "MySQL"
modulo: "DML"
aula: 2
titulo: "Select"
duracao: "03:11"
status: transcrita
conteudo_id: 19059
video_id: "af6aaeed-5a34-4a50-878a-7f505d02461b"
temas: []
---

# Select

[Full Cycle 4.0](../../00-full-cycle-4.md) › [MySQL](../f427-mysql.md) › [DML](f427-m04-dml.md)

← [DML (inserts)](../m04-dml/f427-m04-a01-dml-inserts.md) · [Editar Registro](../m04-dml/f427-m04-a03-editar-registro.md) →

## Transcrição

**[00:00]** Beleza, agora que eu persisti um registro nessa tabela, como que eu faço então para selecionar os dados dessa tabela? Que no final das contas é o que importa, a gente persistir esses dados, para eles terem valor, eu tenho que recuperar esses dados de alguma forma. É bem simples também, então você pode vir aqui, vou fazer abaixo, select, vou fazer um asterisco, esse asterisco não é tão legal, mas é uma das formas, from, eu faço from, e o nome da nossa tabela, e ponto e vírgula no final, para encerrar a instrução. Esse aqui não é recomendado, mas vai funcionar, nesse caso aqui, como é uma tabela muito simples, poucos dados, tranquilo. Mas se você tiver milhões de registros, não é a forma mais apropriada. Então, se eu faço um SELECT asterisco, o que esse asterisco representa? Fala assim, faz para mim, traz para mim todas as colunas dessa tabela.

**[00:47]** Então, ele vai trazer todas. Então, veja que tem ID, name, etc. Então, se todas, tivesse 200 colunas aqui, ia trazer todas as 200. Por que esse asterisco, pensando em desempenho... Em um banco muito grande, onde você tem milhões de registros, não é tão interessante e realmente isso pesa no final do dia, porque ele consome mais recurso computacional da instância onde esse banco está rodando, seja memória e CPU. Porque ele tem que varrer essa tabela para identificar quais são as colunas que existem nela. Então não é interessante. Mas o que eu posso fazer para deixar isso aqui mais otimizado? Ou seja, veja que ele mostra o tempo de retorno. Aqui nesse caso, obviamente, a gente não vai ter essa variação tão grande. Mas, na vida real, isso aqui, no mundo do dia a dia, você especifica quais colunas você quer trazer. Então, eu quero o ID, eu quero o name, eu quero o e-mail, vou trazer apenas as colunas que são interessantes para mim nesse momento, o status.

**[01:43]** Então, para aquela consulta específica, naquela tela específica, naquele relatório específico, eu quero trazer apenas as informações. Beleza, só isso daqui. Não preciso mais nada do que isso. Posso ir aqui e especificar quais colunas eu quero. Deixa eu ver aqui que eu fiz errado. Ah, coloquei uma vírgula aqui, um ponto, aqui é vírgula. Beleza, então vejo que trouxe apenas colunas que eu realmente preciso. Vou pedir aqui para não ficar errado. E é isso. Outra alternativa interessante também, por exemplo, eu tenho um nome aqui, um name, mas lá no meu front-end, ou meu back-end para retornar para o front-end, ele não trabalha com este name aqui. Ele trabalha, por exemplo, um full name, ou um alias para esse nome. As customer name, por exemplo. Ótimo esse exemplo aqui.

**[02:31]** Então eu consigo, no momento de selecionar, renomear o nome dessa coluna. Isso que é bem interessante também. Às vezes você está com um valor sensível e você não retorna o valor em si dele. Você faz um alias. Você renomeia ele. Faz esse AS e o nome que você quer renomear. Então veja, vai ter o mesmo valor aqui, o mesmo resultado, porém o nome da coluna aqui veio com customer name. Então a gente consegue customizar o nome das colunas. O e-mail pode se chamar customer e-mail, Customer status. Enfim, embora fique redundante, mas é para mostrar que é possível. Existe sim essa possibilidade aqui. E ela é bem interessante. Beleza? Então esse aqui é o básico do básico de Select.

---

← [DML (inserts)](../m04-dml/f427-m04-a01-dml-inserts.md) · [Editar Registro](../m04-dml/f427-m04-a03-editar-registro.md) →
