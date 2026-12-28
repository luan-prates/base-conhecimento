---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "PostgreSQL para desenvolvedores"
modulo: "Avançando"
aula: 19
titulo: "Conceitos avançados 2"
duracao: "05:46"
status: transcrita
conteudo_id: 18705
video_id: "dd4a9b98-b465-47da-ad58-764194b407e2"
temas: []
---

# Conceitos avançados 2

[Full Cycle 4.0](../../00-full-cycle-4.md) › [PostgreSQL para desenvolvedores](../f426-postgresql-para-desenvolvedores.md) › [Avançando](f426-m02-avancando.md)

← [Conceitos avançados 1](../m02-avancando/f426-m02-a18-conceitos-avancados-1.md) · [Conceitos avançados 3](../m02-avancando/f426-m02-a20-conceitos-avancados-3.md) →

## Transcrição

**[00:00]** Vamos falar aqui de outra feature do Postgres aqui, de SQL, que é o segredo aqui de relatório, fazer relatório. É uma função que é bem legal de a gente usar, que são as window functions, as funções de janela. O que elas fazem? Elas permitem que você faça cálculo... em grupos de linhas, cálculos matemáticos em grupos de linhas, sem agrupar as linhas visualmente. Pensa assim, o extrato de conta bancária, por exemplo. Você quer mostrar a lista de transações e na frente de cada transação você quer mostrar o saldo total da conta naquele momento. Não o saldo total atual, o saldo naquele momento daquela transação. Então foi mais 10, o saldo ficou 10, menos 5, o saldo ficou 5, entendeu?

**[00:55]** O saldo total daquele momento. Se você usar um group by. Normal. Funciona. Mas as linhas vão desaparecer. E vai virar um resumão. A window function. Usa uma cláusula que chama over. Para criar uma janela paralela de dados. Enquanto mantém. A linha original intacta. Então você consegue ter as duas coisas. Consegue ter visualmente isso. Vamos usar a tabela de vendas que a gente fez dos nossos vendedores aqui no vídeo que a gente falou sobre CTE, que eu acho que vai ficar legal de ver, tá? Vamos pegar aqui, eu quero listar as vendas, mas eu também quero uma coluna, o total de vendas que aquele vendedor já vendeu.

**[01:46]** Então vamos montar o select aqui com isso. Select ID. E o vendedor ID e o valor. Opa, ali já tá errado. Eu escrevi muito errado. E o valor, né? E eu quero a soma do valor. Over, vamos lá. O over que eu falei. Partition by vendedor ID. Test total do vendedor. Beleza.

**[02:39]** Vendedor não existe, existe um vendedor. Aí, vamos lá. Olha o resultado. A linha do ID 1 está intacta, certo? Mas a coluna na frente mostra 1 .300, que é os 500 mais os 800 do vendedor 1. Então, você sabe o total sem agrupar valores, sem você... Sem você destruir a listagem. Então você consegue ver aqui um exemplo claro disso. Acho que um dos problemas mais comuns do dia a dia. Quero listar os clientes todos. Trazendo apenas o saldo da última compra de cada um.

**[03:30]** Se você tentar usar um max pela data. Ou um monte de join. Vai ficar com a consulta super lenta. Certo? O jeito de resolver isso. É usar o row number também. Então, vamos recuperar aqui as vendas mais recentes de cada um. A gente viu aqui a soma total sem destruir as linhas E agora vamos ver as vendas recentes de cada um. Então, aqui o SELECT, ID, VENDEDOR ID, ID, VALOR. E aí, ROW, NUMBER, OVER, PARTITION BY, VENDEDOR ID, PARTITION BY, VENDEDOR ID.

**[04:32]** O que eu fiz aqui? Aqui, então, eu trouxe as vendas mais recentes de cada vendedor. Como se fosse a última compra de cada cliente de uma maneira mais eficiente. Sem usar um max data ou alguma coisa assim. Então, as window functions, né? É muito legal para a gente conseguir fazer esse tipo de cenário. Então, extrato de conta bancária sem agrupar as transações ou a última venda sem tentar alguma gambiarra de código usando o dado ou alguma coisa nesse sentido.

**[05:19]** Tudo feito por esse over e pelo row number aqui. Muito interessante da gente entender essas... essas operações aqui que a gente tem dentro do banco. Certo? Então aqui mais uma demonstração de como a gente consegue aprofundar essas ferramentas, aprofundar isso no dia a dia. Até o próximo vídeo.

---

← [Conceitos avançados 1](../m02-avancando/f426-m02-a18-conceitos-avancados-1.md) · [Conceitos avançados 3](../m02-avancando/f426-m02-a20-conceitos-avancados-3.md) →
