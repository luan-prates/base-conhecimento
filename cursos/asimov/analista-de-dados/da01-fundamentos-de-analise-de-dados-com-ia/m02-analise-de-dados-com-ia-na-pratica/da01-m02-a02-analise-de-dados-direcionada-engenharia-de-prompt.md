---
tipo: aula
curso: "Analista de Dados"
disciplina: "Fundamentos de análise de dados com IA"
modulo: "Análise de Dados com IA na prática"
aula: 2
titulo: "Análise de dados direcionada: engenharia de prompt"
duracao: "04:25"
status: transcrita
conteudo_id: 75602
video_id: "23a534e9-c776-4adf-9343-31ddb2316711"
temas: []
---

# Análise de dados direcionada: engenharia de prompt

[Analista de Dados](../../00-analista-de-dados.md) › [Fundamentos de análise de dados com IA](../da01-fundamentos-de-analise-de-dados-com-ia.md) › [Análise de Dados com IA na prática](da01-m02-analise-de-dados-com-ia-na-pratica.md)

← [Os dois caminhos para analisar dados com IA](../m02-analise-de-dados-com-ia-na-pratica/da01-m02-a01-os-dois-caminhos-para-analisar-dados-com-ia.md) · [Revisando os resultados e o código da IA](../m02-analise-de-dados-com-ia-na-pratica/da01-m02-a03-revisando-os-resultados-e-o-codigo-da-ia.md) →

Material: <https://drive.google.com/drive/folders/1cn39FGOBQnSed0OshBeHrN6i_ro1xlrp?usp=drive_link>

## Transcrição

**[00:00]** Beleza, galera, então vamos lá começar com a nossa análise direcionada de dados. E a análise aqui a gente vai fazer com o mesmo arquivo que a gente já analisou lá na primeira aula, e é esse arquivo aqui, um arquivo CSV de pedidos de um e-commerce brasileiro. Então, esse arquivo aqui está no formato CSV, mas eu já abri ele aqui também no Google Sheets, só para a gente poder dar uma olhadinha. E se a gente for ver aqui em cima os nomes das colunas, tem um ID do pedido, a data de compra, o status, se foi entregue, cancelado, tipo de produto, número de itens, valor, enfim, tem todas as informações aqui. Mas numa análise de dados direcionada, eu já sei de antemão qual é a pergunta que eu tenho para responder nos dados. Então, nesse caso aqui, vamos dizer que eu queira encontrar quais foram os cinco estados de maior faturamento nos dados que eu tenho aqui. Então, eu poderia fazer o seguinte, eu vou pegar essa planilha aqui assim, vou arrastar para dentro do ChatGPT, que já está aberto aqui atrás, vocês vão ver que ele vai carregar a planilha aqui dentro, e aí eu poderia simplesmente botar analise os dados, só que isso faria com que ele fizesse análise que surgir na cabeça do ChatGPT.

**[00:57]** Cada vez que eu pedir para ele fazer uma análise, ele pode fazer coisas diferentes, criar um relatório diferente, fazer o tipo de análise diferente mesmo, então, eu preciso guiar ele para que seja uma análise de dados guiada. E a melhor forma que a gente tem para fazer isso é com um prompt. Então, aqui é um prompt que já tem um papel definido, então, eu estou dizendo o que o ChatGPT tem que atuar, de que forma, o contexto que explica um pouco os dados, a tarefa, então, o que o ChatGPT precisa fazer aqui, e as restrições, o que eu quero que ele entregue, de que forma, de que jeito. Então, nesse prompt aqui, você é um analista de dados sênior, especializado em e-commerce brasileiro. Contexto, estou te enviando a base de vendas da Olist, marketplace brasileiro, pedidos de 2016 e 2018, cada linha e item vendido, com informação de preço, etc e tal. Tarefa, identifique os cinco estados com maior receita total, considerando o preço mais frete, mostre a evolução trimestral da receita.

**[01:46]** E restrições, então, o que eu quero? Apresente um resultado em uma tabela ordenada por receita decrescente. Ignore pedidos com status cancelado, uso gráficos de linha para evolução trimestral, cria uma visualização clara com cores contrastantes para cada estado. Então, vocês podem ver que já está um prompt super simples, eu vou dar Enter aqui para ele ir rodando, mas já é um mínimo direcionamento do tipo de análise que eu quero fazer. Então, aqui assim eu passei esses dados específicos de 2016 a 2018, mas se eu estiver analisando, por exemplo, dados mês a mês, eu poderia já ter esse prompt guardado, estruturado, salvo em algum lugar, de forma que eu só chegaria aqui, mudaria as datas específicas dentro do contexto, e o resto essencialmente ficaria igual, talvez ao longo do tempo eu fosse aprimorando um pouco mais esse prompt. Mas a gente pode ver aqui que ele terminou a análise, então ele avaliou aqui o valor do produto mais o valor de fretes, como sendo a receita, excluiu os pedidos com status cancelado, agrupou por estado do cliente, então para somar os estados, e aqui então ele gera essa tabela final, top 5 estados por receita total, e no final ele gerou ainda alguns arquivos, há um gráfico de evolução trimestral, eu posso clicar aqui, ele já mostra um gráfico bem interessante, então aparece realmente São Paulo aqui que está na cor roxa, está com uma receita maior basicamente em todos os momentos, está analisando aqui vários trimestres, então o último trimestre de 2016, primeiro de 2017, assim por diante, a gente vê os outros estados todos aqui embaixo, mas São Paulo claramente despontando.

**[03:01]** E ele também gerou uma tabela de resultados, então eu imagino que seja essa mesma tabela aqui assim, só que num formato CSV, que eu poderia então abrir, eu vou clicar aqui, ele vai sugerir até para baixar aqui, provavelmente é isso mesmo, a gente pode ver que ele gera uma tabela bem simples aqui assim, essencialmente a mesma informação que a gente tem aqui na interface. E apenas para comparação galera, eu fiz uma outra janela do chat aqui, onde eu simplesmente botei os dados e falei para ele analise os dados. Aí veja que ele faz, claro, ele vai dar análise, também vai dar uns resultados interessantes, só que quando eu boto só analise os dados, ele vai essencialmente dizer qualquer coisa, então ele decidiu dar uma visão geral da operação, porcentagem de status dos pedidos, ele até fez a mesma análise que eu tinha pedido ali dentro, então status com a maior receita ele também botou aqui, mas ele não teria como saber a priori que eu me interessaria por isso, categorias mais lucrativas, botou um insight aqui no meio, botou uma ideia de forma de pagamento, enfim, ele acabou se estendendo um pouco justamente porque eu não dei direcionamento nenhum para ele, então vocês vejam que não foi uma análise de dados nem um pouco direcionada no momento que eu só chego lá, dou os dados e falo analise os dados.

**[04:00]** Por isso que se vocês têm alguma análise recorrente, faz sentido vocês estruturarem um prompt de novo, aqui o prompt está bem pequeno até, está bem mínimo, mas se é algo que vocês sabem que vão ficar fazendo com recorrência, faz sentido então ter esse prompt estruturado. Só que assim galera, a gente só anexou os dados, botou um prompt e aceitou o que a Ea falou, então na próxima aula eu quero mostrar para vocês como é que vocês podem verificar um pouco mais a fundo para garantir que as coisas estão fazendo sentido, então até lá.

---

← [Os dois caminhos para analisar dados com IA](../m02-analise-de-dados-com-ia-na-pratica/da01-m02-a01-os-dois-caminhos-para-analisar-dados-com-ia.md) · [Revisando os resultados e o código da IA](../m02-analise-de-dados-com-ia-na-pratica/da01-m02-a03-revisando-os-resultados-e-o-codigo-da-ia.md) →
