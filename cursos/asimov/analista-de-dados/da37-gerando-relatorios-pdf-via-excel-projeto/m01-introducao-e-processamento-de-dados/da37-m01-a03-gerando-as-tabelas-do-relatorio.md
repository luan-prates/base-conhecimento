---
tipo: aula
curso: "Analista de Dados"
disciplina: "Gerando Relatórios PDF via Excel (projeto)"
modulo: "Introdução e processamento de dados"
aula: 3
titulo: "Gerando as tabelas do relatório"
duracao: "05:16"
status: transcrita
conteudo_id: 1133
video_id: "f696ddc2-cf5a-4fbb-a4e3-ee86d29f4f9d"
temas: []
---

# Gerando as tabelas do relatório

[Analista de Dados](../../00-analista-de-dados.md) › [Gerando Relatórios PDF via Excel (projeto)](../da37-gerando-relatorios-pdf-via-excel-projeto.md) › [Introdução e processamento de dados](da37-m01-introducao-e-processamento-de-dados.md)

← [Processamento inicial da planilha Excel](../m01-introducao-e-processamento-de-dados/da37-m01-a02-processamento-inicial-da-planilha-excel.md) · [Script de processamento de dados](../m01-introducao-e-processamento-de-dados/da37-m01-a04-script-de-processamento-de-dados.md) →

Material: <https://drive.google.com/file/d/1LpFdzK5YK8xBx5eOMD5UME_xHGWMXCmj/view?usp=sharing>

## Transcrição

**[00:00]** Fala galera! Nesta aula então, vamos entender como é que a gente pode fazer a transformação dos dados para gerar as tabelas que a gente quer ter no relatório final. Então, eu já tenho aqui meus dados filtrados e vamos fazer a primeira tabela que a gente quer ter lá, que é o número de vendas por cada um dos produtos e por cada um dos vendedores. Então, para fazer isso, eu vou criar aqui uma outra variável chamada dados vendas, eu posso usar os meus dados filtrados e usar um método que chama pivot table, que é uma forma de pivotar a tabela, muito parecida com o próprio Excel usa na realidade, e eu vou chamar isso e passar os argumentos aqui dentro desse pivot table. O primeiro deles vai ser index, que eu vou dizer qual é a coluna que eu queira que fique no índice, na vertical, e essa coluna vai ser no caso o vendedor.

**[00:47]** O próximo argumento é columns, quais são os valores que eu quero que fiquem na horizontal em cada uma das colunas dessa tabela pivotada, que vai ser o produto. E por fim, quais são os valores que vão ficar dentro da tabela, que vai ser a quantidade, então eu estou olhando aqui o número de vendas que foram feitas, de itens que foram vendidos. E aqui eu tenho que passar ainda uma função de agregação, e o que eu vou fazer é passar agfunc igual a sum, então eu vou somar, na verdade, todas as vendas feitas por cada um dos vendedores. Aqui no final eu ainda quero botar dados vendas, que é para a gente ver a tabela no final depois de rodar aqui, e vocês vejam então, eu consigo ver quanto cada um dos vendedores vendeu de cada um dos produtos, quanto cada um dos produtos foi vendido por cada um dos vendedores. Essa, basicamente, é a mesma tabela que tem lá no relatório, só tem uma questão depois de a gente estilizar um pouco ela, botar uma corzinha, por exemplo, no cabeçalho, aqui nas linhas, mas a informação em si já está pronta, é essa aqui.

**[01:44]** Na realidade, tem uma informação a mais, que é a informação de total, então tem o total aqui por vendedor e o total por produto aqui embaixo, e para a gente fazer isso no PivotTable é muito simples, a gente só precisa adicionar o argumento margins igual a true, que ele automaticamente já vai botar o valor total aqui na linha embaixo e na linha aqui na direita. E além disso, para ficar um pouco mais de acordo com o português, o que eu posso fazer ainda é passar o margins name e passar agora total, porque isso daí vai ser o nome então que vai ficar nessas duas, nessa linha aqui de baixo e nessa coluna aqui da direita, então agora eu tenho a linha de total e a coluna de total para cada um dos casos. E a última coisa que eu quero fazer, eu posso ordenar, na verdade, essa coluna total aqui para que fique do vendedor que vendeu menos para o vendedor que vendeu mais e o total continua embaixo, então eu vou dar ainda no final aqui desse PivotTable, vou dar ainda sort values e vou passar aqui o argumento buy total, vocês vão ver que agora vai ficar ordenado, o vendedor que menos vendeu em cima e assim por diante crescendo até o que mais vendeu e aqui depois embaixo no final o total.

**[02:50]** Então essa é a tabela de quantidade de vendas de cada um dos produtos, já está aqui pronta, esse é o código que a gente vai utilizar. E se vocês pararem para pensar, o de volume de vendas é muito parecido, a única diferença é que ao invés de utilizar a quantidade, eu vou utilizar o valor da venda, então é só trocar essa coluna pela outra aí do lado. Vou até copiar esse código aqui, agora vou só mudar o nome da variável aqui para dados, volume, e mudar aqui embaixo também, e agora ao invés de quantidade a gente vai ter então o valor da venda, se eu rodar agora aqui vocês vão ver que vai funcionar, ele vai ficar aqui calculando então quanto cada um dos vendedores vendeu agora em volume, em reais, e para cada um dos produtos também quanto que foi vendido. Que assim dá um pouquinho ruim porque a formatação está como float, mas mais para frente eu vou mostrar para vocês como é que a gente vai formatar isso, para que fique bonitinho lá com R cifrão e fique duas casas decimais representando centavos depois.

**[03:47]** E por fim então a última coisa que eu queria fazer aqui é calcular o ticket médio, então qual é que é o valor médio da venda que cada um dos vendedores está fazendo, isso é mais simples até do que esse pivot table, tudo que a gente precisa fazer é pegar os dados filtrados, dar um group by, então vou agrupar por cada um dos vendedores, e eu vou acessar a coluna de valor venda e tirar a média, simplesmente isso, então aqui a gente já vê que a gente tem ticket médio de cada um dos vendedores. O único detalhe nesse caso é que como eu estou pegando só uma coluna aqui, ele está retornando como uma série, uma série do Panas, como se fosse só uma coluna, mas na realidade eu gostaria que ficasse num formato de tabela para que depois facilitasse no momento que eu fosse converter todas essas coisas aqui para dentro do PDF, e para fazer isso eu posso simplesmente forçar passando uma lista aqui dentro, então eu estou passando agora dentro desse group by, é uma lista onde eu estou só passando uma coluna, mas por ser uma lista o Panas já vai ser forçado a manter isso como um data frame.

**[04:48]** Então rodando de novo, vocês vejam que é a mesma informação, mas agora aparecendo num formato de tabela, não mais como uma série do Panas. Então para o processamento de dados é basicamente isso, é bastante simples, claro que dependendo do que vocês quiserem fazer pode ser que seja um pouco mais complexo, mas a ideia aqui é que a gente vai pegar essas tabelas agora e começar a passar para dentro do PDF. Mas antes de fazer isso, eu quero estruturar esse código que a gente montou aqui dentro de um script para que já fique estruturado dentro do projeto, isso a gente vai fazer na próxima aula, até lá.

---

← [Processamento inicial da planilha Excel](../m01-introducao-e-processamento-de-dados/da37-m01-a02-processamento-inicial-da-planilha-excel.md) · [Script de processamento de dados](../m01-introducao-e-processamento-de-dados/da37-m01-a04-script-de-processamento-de-dados.md) →
