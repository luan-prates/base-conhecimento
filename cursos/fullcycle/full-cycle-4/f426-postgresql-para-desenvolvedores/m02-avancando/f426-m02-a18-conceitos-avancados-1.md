---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "PostgreSQL para desenvolvedores"
modulo: "Avançando"
aula: 18
titulo: "Conceitos avançados 1"
duracao: "16:53"
status: transcrita
conteudo_id: 18704
video_id: "866f1272-194d-4909-b20a-3ef41b6dc2fd"
temas: []
---

# Conceitos avançados 1

[Full Cycle 4.0](../../00-full-cycle-4.md) › [PostgreSQL para desenvolvedores](../f426-postgresql-para-desenvolvedores.md) › [Avançando](f426-m02-avancando.md)

← [Hands On 6](../m02-avancando/f426-m02-a17-hands-on-6.md) · [Conceitos avançados 2](../m02-avancando/f426-m02-a19-conceitos-avancados-2.md) →

## Transcrição

**[00:00]** Bom pessoal, agora que a gente passou por todo o curso introdutório, entendeu legal aqui alguns conceitos, algumas ferramentas, algumas funcionalidades do Postgres, vamos fazer aqui um gostinho, vamos passar um pouquinho sobre alguns conceitos mais avançados de forma prática aqui. Eu acho que é legal só para vocês verem o potencial da ferramenta. E aí, claro, evoluírem e buscarem outros... Evoluir o curso aqui e buscarem mais conhecimento do assunto, certo? Então, vamos lá. A gente já entendeu como funciona o MVCC, índices, tipos. Vamos levar o nível aqui do SQL mesmo, né?

**[00:49]** E vai ser tudo aqui no terminal, bem simples. Só pra gente ter esse gostinho, como eu falei. Acho que a primeira coisa que eu vou falar... É sobre o Common Table Expressions. Sabe, geralmente quando a gente está desenvolvendo alguma coisa, é mais fácil. O que é mais fácil? A gente trazer os dados para a memória da nossa aplicação. Certo? Seja em Node, Java, Python, tudo faz. Você traz os dados todos para a memória da aplicação. E aí você usa laços de repetição, como map, filter e tudo mais, para organizar tudo o que você precisa. Isso é muito fácil, porque você tá tudo em código, é mais fácil você trabalhar, né? Essa é a sensação que a gente tem. Mas isso é terrível pra performance, terrível. Isso fica muito lento.

**[01:41]** O banco de dados é muito mais rápido pra fazer cruzamento de dados do que a nossa aplicação. Isso é um fato. Por isso que a gente usa esse Common Table Expressions, né? O CTE. A sigla, né? CTE. Então, sabe quando você tem que fazer um filtro baseado no resultado de outro filtro? É assim, né? O extinto é criar uma subquery, né? Então você faz um select dentro do where de outro select. Todo mundo já fez isso. Quando a regra de negócio cresce, assim, você vai ter um select dentro do where de outro select, que tá dentro do where de outro, que tá dentro do where de outro.

**[02:27]** Você tem lá quatro subqueries alinhadas, né? Primeiro fica impossível de ler esse select, ele fica muito complicado de ler e de debugar, então nem se fala o CTE, né? Como não tem word expression ou a cláusula WITH — por exemplo, permite que você extraia essas subqueries para o topo do seu script, como se fossem variáveis temporárias. Vamos fazer aqui uma ação, uma ação mais prática. Demorou um pouquinho para escrever, mas acho que vai ficar melhor de entender, né? Vamos criar uma tabela aqui, CREATE TABLE vendas, vai chamar a tabela. Ela vai ter um id, que é um serial, ela vai ter um vendedor, id do vendedor, que vai ser um int, ela vai ter um valor, que é numeric. Certo, certo, vamos lá. Criar essa tabela.

**[03:30]** Criada a tabela. Agora a gente insere. Insere dados. Insert. Vendas. Vou pôr o ID do vendedor. E vou pôr o valor. Certo? Certo. E os valores serão. O ID do vendedor é 1. E o valor é 500. Opa. 9 não dá. 1 e 500. Vamos colocar mais um aqui. 1 e 800. E eu vou colocar agora outro vendedor. Vendedor dois vendeu sim, e o vendedor três vendeu dois mil. Beleza, beleza. Estão lá quatro linhas inseridas na nossa tabela de vendas, certo?

**[04:22]** Onde que dá uma tabela com o vendedor, valor e seria o quê? Quatro linhas, não. Vendeu um, vendeu 500, depois em 800. O vendedor dois vendeu, o vendedor três vendeu 2000. Agora eu quero saber quais vendedores venderam acima da média. Vamos fazer com subquery primeiro, pra vocês entenderem. Vai ficar meio bagunçado, mas vamos lá. Vamos fazer o SELECT no div vendedor id, opa, vendedor id, que é, e a soma do valor da tabela vendas, certo? Então, eu quero pegar o ID do vendedor. Está escrito errado, inclusive.

**[05:11]** O ID do vendedor e a soma de valores da tabela vendas. É isso? É isso. E eu quero que seja agrupado. Quero que seja agrupado pelo ID do vendedor. Que tenha, ou seja,, a soma do valor maior. Eu quero que a soma do valor seja maior do que quero que seja maior que a média, né? Então, eu tenho que fazer aqui um SELECT AVERAGE TOTAL, PROM, SELECT SUM VALOR, TOTAL PROM, VENDAS GROUP BY VENDEDOR. Vou fechar aqui, fechar aqui.

**[06:26]** Tá certo? Ficou horrível de ler, né? Vamos ser bem sinceros. Então, eu quero os vendedores que venderam acima da média. Então, eu quero a soma dos vendedores, mas eu quero que eles agrupem por vendedores, tendo a soma como uma média do valor total de vendedores. Nossa, ficou ruim de ler, mas tá aí. O vendedor 3 vendeu acima da média aqui, porque vendeu 2 mil, o vendedor 1 vendeu aqui 1.300. Ele fez, mas ficou muito, muito confuso, né? Vamos refatorar aqui usando uma CTE. Vamos usar aqui a cláusula WITH, né?

**[07:13]** Vou fazer um corte aqui, mas vamos lá. Então, ficou muito ruim de ler, né? Ficou ali... Mostrou os dois vendedores, mas muito ruim de ler. Vamos tentar fazer com a cláusula WITH que eu comentei. Então, se eu escrever aqui WITH vendas por vendedor. como SELECT vendedor_id e a soma do valor como total da tabela de vendas agrupado pelo vendedor. Certo? Então, vendas por vendedor, certo?

**[08:02]** Vendas por vendedor vai ser um SELECT do vendedor e a soma dos valores. Como total da tabela de vendas agrupado pelo vendedor. Beleza. Então, eu quero vendas do vendedor. E aí, eu quero a média geral também. Então, a média geral será SELECT. SELECT. A média do total, que a gente definiu antes, que o total é a soma dos valores. Então, está aqui. A soma dos valores é o total. Então, eu quero que a média geral seja uma SELECT que é a média do total, como isso vai ser uma média, da tabela, da tabela não, né, do meu SELECT anterior, da minha tabela vendas por vendedor.

**[08:56]** Então, né, eu fiz, eu defini aqui que o vendas por vendedor tem isso, é esse SELECT dos vendedores das somas, então eu quero que a média geral pegue a média do total a partir desse SELECT aqui. Certo? Então, vendas por vendedor. E aí, como eu quero saber os vendedores que venderam acima da média, eu tenho que fazer o meu SELECT aqui. Então, SELECT * FROM vendas por vendedor. É... vendas por vendedor. Tá certo. SELECT * FROM vendas por vendedor WHERE o total seja maior do que o SELECT média com média geral. Então, vamos lá.

**[09:56]** Agora ficou mais fácil de ler. Primeiro, eu calculo as vendas. Então, eu pego aqui, vendas por vendedor. Qual é o cálculo, quantas vendas por vendedor. Depois, eu calculo a média. A média é a média do total das vendas dos vendedores. E aí, sim, eu cruzo as informações. Ficou bem mais fácil de ler do que o SELECT anterior. E o resultado está aí exatamente igual. Só que de um jeito muito mais... fácil de ler na minha visão. O Postgres, ele entende e ele otimiza essa consulta perfeitamente. Então, por isso que fica mais fácil de ler, mais fácil de escrever e a performance é melhor até do que aquele SELECT com subquery dentro de subquery que eu falei.

**[10:43]** Vamos fazer um outro exemplo aqui falando de hierarquias. Vamos lá, você tem uma tabela de categoria. Onde a categoria tem uma categoria pai. Um ID de categoria pai. Como que você monta essa árvore completa? No backend. Geralmente, você pega e faz um loop infernal, que consulta o banco. Sei lá. N vezes. Até você conseguir montar essa hierarquia completa. No Postgres. Usando aqui CT. A gente tem o. parente aqui da cláusula with, que é o with recursive. Então, vamos fazer um exemplo aqui. Eu criei uma tabela.

**[11:29]** Eu vou criar de novo com vocês para ficar mais fácil de ver. Então, a tabela de funcionários que eu criei aqui. Funcionários. Vamos criar de novo. Vamos criar a tabela de funcionários. Funcionários. Create table funcionários. Ela vai ter... O id que é um serial, opa, não sei o nome, id serial, ela vai ter um nome, que é um text, e ela vai ter aqui o chefe id, o id do chefe que é o int. Bom, é o que eu falei, você tem uma categoria e um id pai, né, então a categoria aqui, você tem o id do funcionário e tem o id do funcionário que é chefe desse funcionário, né, então id pai. Então como que você monta isso?

**[12:15]** Tá criado também. Vamos inserir os dados? Para a gente conseguir fazer essa... Visualizar esse select aqui. Então vamos lá. A gente vai inserir na funcionários. Vamos inserir três funcionários aqui. Vamos lá. Primeiro. O funcionário 1 vai ser a diretora. Diretora. Ela não tem chefe. Alguns não tem chefe. A maioria tem, né? Vamos lá. A gente aqui... Vai inserir o gerente. O gerente, o chefe dele é a diretora. E a gente vai inserir também o analista. O analista, o chefe dele é o gerente.

**[13:09]** Beleza, está inserido. E aí, vamos lá. Vamos fazer uma... é uma única query que vai conseguir pegar esses aí de spice conforme eu falei né a gente usa aqui o certo vou montar aqui um será que fiz um pouquinho mais complicadinho mas que que ele vai fazer ele vai pegar a diretora e depois vai ficar em looping automático até chegar no último analista, certo? Tudo isso com um único acesso ao banco. Então, vamos lá. A gente tem que criar uma hierarquia aqui. Hierarquia. Hierarquia. O WITH RECURSIVE hierarquia. X. E aí, vamos lá.

**[13:59]** A gente tem que selecionar a diretora. Então, select. ID. Nome. Chefe. ID. Um. As. Nível. Pronto. Funcionários. Where. Chefe. ID. Snoop. Peguei aqui a diretora, certo? Aí a gente vai dar union, union all, chefe de snoop, union all, ponto select, select, f .id, f .nome, f .nome, chefe de, e aí a gente vai ter aqui o nível, mais um.

**[14:56]** Funcionários. Funcionários. F. Inner Join. Com hierarquia. Hierarquia. H. Ou. Lf. chefid. Igual. H. Id. Beleza. E agora a gente dá um select. Select. Asterisco. From. Hierarquia. Então, como eu falei, ele vai selecionar a diretora, depois vai ficar em looping, até achar o último analista. Isso com um único acesso ao banco de dados.

**[15:45]** Esse táxi. Errei. Escrevi. Funcionar. Esse ponto é errado, né? Aí não dá certo. Tem esse P perdido aqui. De novo. Inner. Escrevi inner errado. Eu tô ruim. Aí, foi. Então vamos lá, a gente conseguiu montar esse select recursivo com um acesso só ao banco de dados, também otimizado pelo Postgres. Então assim, imagina assim, tem três linhas aqui na tabela, mas imagina uma tabela muito maior, uma quantidade de linhas muito maior, você ia ter que ficar fazendo select em cima de select para conseguir montar essa hierarquia aqui corretamente. Certo? Então, esse aqui é um dos grandes ganhos aqui de usar como um Table Expressions.

**[16:43]** Eu acho que é legal para aprofundar. É uma das ferramentas aqui que o Postgres tem de muito valor, certo? Até a próxima, pessoal.

---

← [Hands On 6](../m02-avancando/f426-m02-a17-hands-on-6.md) · [Conceitos avançados 2](../m02-avancando/f426-m02-a19-conceitos-avancados-2.md) →
