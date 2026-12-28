---
tipo: aula
curso: "Analista de Dados"
disciplina: "SQL na prática: domine bancos de dados PostgreSQL e pgAdmin"
modulo: "Acesso Avançado"
aula: 4
titulo: "Testando novas tabelas – Exploratória"
duracao: "07:25"
status: transcrita
conteudo_id: 841
video_id: "8181b500-50ee-4b0f-88d1-f2d419ff3a01"
temas: []
---

# Testando novas tabelas – Exploratória

[Analista de Dados](../../00-analista-de-dados.md) › [SQL na prática: domine bancos de dados PostgreSQL e pgAdmin](../da38-sql-na-pratica-domine-bancos-de-dados.md) › [Acesso Avançado](da38-m05-acesso-avancado.md)

← [Solução dos Desafios – Parte 3](../m05-acesso-avancado/da38-m05-a03-solucao-dos-desafios-parte-3.md) · [Quiz – Acesso avançado](../m05-acesso-avancado/da38-m05-a05-quiz-acesso-avancado.md) →

Material: <https://drive.google.com/drive/folders/1gLhyMiPEVr5q8lPBFwGT3rDRnJyp4KJD?usp=sharing>

## Transcrição

**[00:00]** Fala pessoal, tudo bem? Essa deve ser uma aula muito mais simples do que as aulas anteriores. Essa aula é muito importante, na verdade, para os materiais que estão por vir daqui pra frente. Que a gente vai ter só mais um material e mais dois quizzes também na sequência do encerramento. Então, eu peço que vocês prestem atenção. É simples, mas é muito importante que vocês entendam o conceito, tá? Então, nessa aula a gente vai estar falando sobre testar novas tabelas. Se vocês notaram, quando a gente inseriu todos os dados, obviamente vocês notaram porque foi muito trabalhoso inserir os dados dentro da nossa base de dados. Mas existem outras tabelas que não somente o CUSTOMERS. Inclusive tá escrito CUSTOMERS errado, eu vou arrumar. Elas também fazem parte do que a gente chama de base de dados, como a gente viu lá no comecinho. Que pode ser referenciado como BB, DB, database, tanto faz.

**[00:48]** O importante é que significa a mesma coisa. A gente pode acessar elas, e quando eu digo elas, eu digo as tabelas, não as bases de dados, né? Individualmente, apenas alterando um pouquinho a sintaxe dos desafios que a gente propôs, de uma maneira que a gente vai ver daqui pra frente, tá? Então, anteriormente em um dos desafios a gente acessou os primeiros cinco records, as primeiras cinco linhas da tabela CUSTOMERS com o seguinte código. A gente selecionou tudo da tabela CUSTOMERS. Obviamente, a gente usou a sintaxe de POSTGRES, então foi tudo da tabela PUBLIC.CUSTOMERS, entre aspas, duplas. A gente limitou em cinco, pra gente ver simplesmente os cinco primeiros records, tá? Pra acessar a outra tabela, bastaria a gente alterar uma porção da sintaxe. Então, a gente selecionaria tudo de uma outra tabela, PUBLIC. e o nome da outra tabela, e limitar por cinco, não muda nada.

**[01:38]** Como, por exemplo, a nossa tabela ORDERS. Então, eu vou abrir aqui o nosso pgadmin, aqui foi onde a gente parou nos exercícios anteriores, tá? Então, não se estresse. Mas, como vocês podem ver aqui do lado, a gente tem todas as nossas tabelas, tá? Então, aqui nas nossas tabelas a gente tem outras. A gente tem, tipo, a ORDERS, ORDER DETAILS, EMPLOYEES. Então, vamos puxar o ORDERS. Então, a gente poderia selecionar tudo de PUBLIC.ORDERS. E eu só vou limitar a cinco aqui, só pra gente não ler absolutamente tudo. Mas, quando a gente roda isso daqui, a gente tem os cinco primeiros resultados da nossa tabela ORDERS. E o mesmo a gente poderia fazer pra SHIPPERS. A gente poderia fazer pra EMPLOYEES. E todas essas tabelas são tabelas que estão dentro da nossa base de dados aqui do lado.

**[02:26]** Que a gente pode ver, a gente pode se relacionar com elas. Até porque, como a gente viu no início, elas têm KEYS e IDs em comum. Como, por exemplo, se a gente for ver aqui o CUSTOMERS. O CUSTOMERS já estão abissoados, na verdade. Mas vamos ver, por exemplo, aqui o ORDER DETAILS. Então, no ORDER DETAILS a gente tem o ID da ordem, o ID do detalhe da ordem, o produto, a quantidade. Se a gente for ver ORDER aqui... ORDERS, perdão. Escrevi errado. Se a gente for ver ORDER, a gente tem uma outra coluna que se relaciona. Que é o ORDER ID, que pode se relacionar com o ORDER DETAILS, e assim por diante. Assim como aqui, a gente também tem quem foi que pediu essa ordem específica. E se a gente tem o CUSTOMER ID, a gente consegue relacionar com a tabela de CUSTOMERS, eventualmente, que tem o CUSTOMER ID.

**[03:16]** Então, puxando pelo CUSTOMER ID da tabela de ORDERS, a gente consegue entender quem fez aquela ordem. E essa é a magia do SQL. A gente montar um esquema onde a gente pode relacionar essas tabelas por colunas relativamente em comum. Elas não necessariamente precisam ter o mesmo nome, mas elas precisam conter uma informação que se comunica. E cabe a quem programou, a quem modelou esses dados, fazer com que essas informações se comuniquem lá dentro. E normalmente tu bota o mesmo nome da coluna, pra que ela tenha uma acessibilidade, digamos assim, pra quem vai vir usar, utilizar esse código, utilizar esse esquema, utilizar essas tabelas no futuro dentro de um sistema. Tá beleza? E por que eu tô falando isso? Aos poucos a gente vai notando aqui um padrão e uma estrutura de sintaxe de SQL, que ela basicamente se pauta em selecionar o quê, né, geralmente aqui a gente especifica as colunas.

**[04:15]** Da onde a gente vai selecionar, ou seja, de qual tabela. E as condicionais. Lembrando que no quê a gente pode utilizar a nossa keyword count, tá, mas é bem específico. Assim como a gente pode selecionar distintivamente com select distinct. Mas, todos os exercícios, todos os problemas que tu teve até agora, eles se baseiam nesse princípio. Que tu tá selecionando o quê, da onde e por quê. E quando eu digo por quê, é como tu encapsula o que tu tá selecionando. Quais são os motivos pelos quais tu tá selecionando isso daí. Então, observando que todos os exercícios anteriores, eles podiam ser refeitos utilizando as outras tabelas. Se adaptando as condicionais, as respectivas colunas e os questionamentos. Porque a sintaxe é sempre essa. É uma linguagem, como portuguesa, a gente tem sempre uma base sobre algumas frases.

**[05:02]** Mas como a gente pode fazer pra abordar tabelas de maneira simultânea? Como eu falei pra vocês, a gente pode relacionar o ID in orders com o ID dos customers e assim por diante. Pra que as nossas pesquisas a uma base de dados sejam feitas de maneira eficiente e prática. Que é o foco desse curso. A gente tá aplicando SQL a problemas reais. Então, nos próximos tópicos a gente vai abordar o que a gente chama de Joints na SQL. Que eu julgo ser a parte mais importante do SQL. Mas vai agregar pra vocês, sendo bem honesto, a Queries, agregar a eficiência, a boas práticas. E a maneira de tu poder dizer, poxa, eu sou proficiente em SQL. Eu sei fazer consultas otimizadas. Eu sei fazer algo que talvez não possa ser feito com ferramentas triviais. Talvez algo que possa ser feito no Pandas, mas não existe com tanta facilidade.

**[05:51]** Algo que não é feito com tanta facilidade no Excel. E a partir do momento tu extrapola muito essa ferramenta. Então é uma maneira de pivotar os dados semelhante ao Merge do Pandas. Mas aqui a gente vai ter algumas coisas a mais. E o mais importante, a gente vai ter muito mais velocidade. Então se tu tá tratando com grandes dados. Se tu quer tratar com eficiência. Se tu quer ter um programa robusto. Esse é o caminho. Utilizar SQL. Beleza? Então na próxima aula a gente vai começar a aprender sobre Joints. Só dei essa introdução pra gente lembrar que a gente pode testar novas tabelas no emulador. Então peguem esse padrão de código. Peguem esse padrão, essas ideias aqui. Explorem as próximas tabelas. Então antes de tu passar pra próxima aula, para. Explora as próximas tabelas. Leia quais são as colunas. Pega um papel. Pega uma caneta e escreve. Lê sobre as próximas colunas.

**[06:37]** E entende como esses esquimas, eles se relacionam entre si. Se vocês tivessem esse esquima nas mãos. Qual é a relação que vocês veem entre uma tabela X e uma tabela Y? E dada essa relação, como é que tu poderia talvez. Talvez essa seja uma relação entre uma terceira tabela. Então é isso que eu peço pra vocês pra próxima aula. Pausem aqui. Trabalhem um pouquinho no PGG Admin. Vão atrás dos dados. Olhem as tabelas. Que quando a gente for tratar de Joints. A gente vai dar uma corridinha um pouquinho a mais. Pra gente poder exercitar. Beleza? Então muito obrigado quem acompanhou até aqui. Eu sou o Rodrigo Mazzalotti. A gente está se encaminhando para o fim do curso. Logo mais a gente vai estar tratando de Joints. E eu espero que tu esteja entendendo da melhor forma. Qualquer dúvida, comentário. Feedback positivo, feedback negativo. Deixe que seja construtivo. Por favor, deixe aqui nos comentários. Ou mandar na comunidade do Discord.

**[07:22]** Muito obrigado e até a próxima aula. Valeu.

---

← [Solução dos Desafios – Parte 3](../m05-acesso-avancado/da38-m05-a03-solucao-dos-desafios-parte-3.md) · [Quiz – Acesso avançado](../m05-acesso-avancado/da38-m05-a05-quiz-acesso-avancado.md) →
