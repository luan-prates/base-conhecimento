---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "PostgreSQL para desenvolvedores"
modulo: "Avançando"
aula: 11
titulo: "Hands on 4"
duracao: "05:44"
status: transcrita
conteudo_id: 18681
video_id: "d2cf7c9d-71ca-4d02-acb1-f193056b8e35"
temas: []
---

# Hands on 4

[Full Cycle 4.0](../../00-full-cycle-4.md) › [PostgreSQL para desenvolvedores](../f426-postgresql-para-desenvolvedores.md) › [Avançando](f426-m02-avancando.md)

← [Explain](../m02-avancando/f426-m02-a10-explain.md) · [Jsonb](../m02-avancando/f426-m02-a12-jsonb.md) →

## Transcrição

**[00:00]** Bom pessoal, vamos fazer aqui então o nosso teste prático aqui para ver o Explain em ação e vendo aqui como o índice faz uma diferença. Eu estou usando aqui um banco de dados de estudo que é o Pagila. Ele tem já uma tabela de filmes e que vai ajudar a gente. A gente pode até validar o tamanho que essa tabela está. Vamos fazer aqui um select, count1. A tabela tem mil linhas. Mil linhas vai ser pouco para a gente fazer esse teste aqui. Como mil linhas é pouco, ele dificilmente vai utilizar o índice para fazer uma consulta, porque é muito mais rápido, por exemplo, ele colocar tudo em memória e consultar do que fazer um filtro antes de colocar em memória.

**[00:54]** Então, vamos aumentar esse número de linhas aqui. Eu vou pegar um insert aqui. Deixa eu copiar. Beleza. Esse insert aqui vai inserir um monte de linha aqui na nossa tabela. Pronto. Inseriu aqui, vamos ver agora como que tá. Opa, saí do Postgres. Vamos lá, fazer de novo. O select, count1, count2. Beleza. Agora eu tenho 101 mil linhas. Agora eu acho que isso já vai fazer uma certa diferença. Vamos lá, vamos usar então o explain analyze e vamos fazer um select aqui, select ftitle freleaseyear, frequenhate, vamos colocar aqui o título, o ano de lançamento, a taxa de locação da tabela filme, vamos botar um where aqui, o ano de lançamento.

**[02:14]** É igual a 2006 e a taxa de aluguel é maior que 2.99. Então vamos rodar esse explain analyze e vamos ver como que ele vai fazer essa consulta. Pronto. O que a gente pode ver aqui então? Ele fez um Sequential Scan, que é o mais lento que tem. Porque não existe índice para fazer consulta pelo ano de lançamento e pela taxa de locação. A gente pode ler aqui. que ele demorou 26 milissegundos para fazer a execução, certo? E a gente tem uma diferença aqui, ó, entre o que está no plano e o que retornou. Beleza. Isso mostra o que a gente falou antes aqui, né?

**[03:04]** Que o plano talvez não esteja muito adequado, ele fez um Sequential Scan que é mais lento. Vamos tentar otimizar essa consulta então. Vamos colocar, vamos criar um índice aqui. Vamos criar um índice composto. Um índice composto das duas tabelas, das duas colunas que estão no nosso where. Então, a gente tem que criar um índice na release year e na rental rate. E, como ele é um índice composto, para ele ser utilizado, a minha consulta tem que consultar a tabela líder aqui. Que vai ser a release year. A coluna líder, desculpa, que vai ser a release year. Então, vamos fazer aqui. Criar índice. O índice na filme. Pelo ano e pela taxa. Filme. E aí vai ser quais colunas?

**[03:51]** Na release year e na rental rate. Beleza. Tá certo? Criar o índice. Esse é o nome do índice. Tá bom. Pronto. O índice está criado. E agora eu vou só executar o mesmo explain analyze de novo. E dessa vez eu espero que ele vai utilizar o índice que eu acabei de criar. Vamos ver? Tá aí. Olha aqui, pegou o bitmap index scan, que é o outro tipo de scan que a gente viu lá, que separa por um bitmap. E olha a diferença do tempo de execução, de 26 milissegundos para 8 milissegundos. Então pensa que eu nem fiz o comando lá de melhorar estatísticas, né? Eu nem executei o comando de analyze.

**[04:37]** E mesmo assim a gente teve esse ganho bem expressivo entre... usar o índice ou não usar o índice. Então, antes no Sequential Scan, 26 milissegundos, depois aqui utilizando o índice, 8 milissegundos. Se a gente extrapolar isso para tabelas ainda maiores, conjunto de tabelas, aqui eu estou falando de uma tabela só de 100 mil linhas, e já deu essa diferença. Então, mostra aqui o grande potencial e o grande impacto que tem esse tipo de... melhoria de performance aqui, né, de otimização nas nossas consultas. Então, vamos lá. Aqui o resumo do laboratório. Fiz uma consulta usando o EXPLAIN ANALYZE, a gente viu que sem o índice ela fez um Sequential Scan, depois a gente criou o índice, rodou a mesma consulta e viu aqui que ela utilizou o Index Scan e também reduziu o tempo de execução consideravelmente, certo?

**[05:35]** Eu acho que aqui já deu para ter uma ideia de como a otimização faz diferença no dia a dia. Então, para o módulo 5 era isso. Até a próxima.

---

← [Explain](../m02-avancando/f426-m02-a10-explain.md) · [Jsonb](../m02-avancando/f426-m02-a12-jsonb.md) →
