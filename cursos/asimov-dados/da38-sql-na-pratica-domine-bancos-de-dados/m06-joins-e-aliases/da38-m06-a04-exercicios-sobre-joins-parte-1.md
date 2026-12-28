---
tipo: aula
curso: "Analista de Dados"
disciplina: "SQL na prática: domine bancos de dados PostgreSQL e pgAdmin"
modulo: "Joins e Aliases"
aula: 4
titulo: "Exercícios sobre Joins – Parte 1"
duracao: "03:29"
status: transcrita
conteudo_id: 837
video_id: "81cf621c-f713-40fa-b5ce-5c739a172d30"
temas: []
---

# Exercícios sobre Joins – Parte 1

[Analista de Dados](../../00-analista-de-dados.md) › [SQL na prática: domine bancos de dados PostgreSQL e pgAdmin](../da38-sql-na-pratica-domine-bancos-de-dados.md) › [Joins e Aliases](da38-m06-joins-e-aliases.md)

← [Aliases em SQL](../m06-joins-e-aliases/da38-m06-a03-aliases-em-sql.md) · [Resolução de Joins – Parte 1](../m06-joins-e-aliases/da38-m06-a05-resolucao-de-joins-parte-1.md) →

Material: <https://drive.google.com/drive/folders/1gLhyMiPEVr5q8lPBFwGT3rDRnJyp4KJD?usp=sharing>

## Transcrição

**[00:00]** Fala pessoal, sejam bem-vindos a mais uma aula aqui do nosso curso de SQL. Nessa aula em específico a gente vai começar os nossos desafios e exercícios sobre Joins. A gente vai ter duas baterias de exercícios sobre Joins, onde eu vou primeiro passar os exercícios para vocês e depois eu vou solucionar eles com vocês e explicar passo a passo sobre a minha solução. Então, a primeira bateria de exercícios a gente vai cobrir aqui. Lembrando que essas perguntas são projetadas para a gente usar o uso de diferentes tipos de Join, juntos com os aliases, como Inner Join, Left Join, Right Join e Full Join. Lembram que lá no início desse curso a gente botou um monte de tabelas dentro do nosso PGAdmin. Então, para esse exercício em específico a gente vai começar a utilizar todas essas tabelas porque a gente tem a possibilidade agora de fazer Joins.

**[00:45]** As três tabelas que a gente vai utilizar, eu vou passar para vocês antes porque já vai facilitar algumas coisas para não ter que ficar abrindo todas as tabelas, vão ser CUSTOMERS, ORDERS e EMPLOYEES. Ou seja, a nossa tabela de clientes, a nossa tabela de ordens, ou seja, de compras basicamente e a nossa tabela de funcionários. Pergunta 1. Como você consultaria o nome do cliente, ou Customer Name, e o nome do funcionário, First Name e Last Name, então eu quero tanto o primeiro nome quanto o último nome desse funcionário, para cada pedido específico? Pergunta 2. Como você encontraria todos os pedidos feitos por clientes de um determinado país, como por exemplo, Brasil? Lembrando que o nosso Data Set está em inglês, então essa questão aqui, talvez vocês não pesquisem assim, porque em inglês Brasil se escreve com Z.

**[01:35]** Pergunta 3. Como você listaria todos os clientes e os pedidos associados a eles, incluindo clientes que não fizeram nenhum pedido? E pergunta 4. Como você mostraria todos os pedidos e os nomes dos clientes associados, incluindo pedidos que não tem nenhum cliente associado? A pergunta 3 e a pergunta 4, elas são basicamente o inverso uma da outra, vocês vão ver que só mudando um termo, ou talvez só invertendo algumas coisas, elas se resumem da mesma maneira. O que eu falo para vocês para essa resolução de exercício aqui? Leiam com calma cada pergunta, entendam o que cada pergunta quer, o que cada pergunta quer trazer de coluna como resposta, e dados essas colunas, quais são as tabelas que vocês acham que vão trabalhar em cima.

**[02:22]** Então essa é a maneira mais fácil de vocês resolver esses exercícios, também prestar atenção o que são as condicionais, o que são as colunas, o que são as tabelas, e dessa maneira vocês vão poder agregar os dados da maneira mais efetiva possível, mais eficiente possível, e também trazer os resultados de maneira correta utilizando Joins, Alliances e as funções de agregação. Então tentem bastante, conversem nos comentários com os professores, também com outros alunos, pesquisem, vão atrás, o Google está aí para isso, então vão atrás do material, porque quando vocês estiverem programando sozinho num projeto pessoal, num projeto grande, não vai ter aba de comentários. Então pesquisem, vão atrás, deu erro? O que significa esse erro? O que significa esse valor de erro? Não sei sintaxe, posso voltar atrás nas aulas ou posso pesquisar sintaxe na internet também, não faz mal.

**[03:10]** Então pesquisem, vão atrás, qualquer coisa enviem nos comentários também, a plataforma é pra isso, é pra gente aprender, é pra gente estar aqui trabalhando junto, mas eu quero que vocês botem bastante esforço pra resolver isso daqui sem olhar as questões de resolução e também sem ficar questionando pras outras pessoas diretamente, tá bem? Então muito obrigado pra quem acompanhou, a próxima aula a gente vai estar resolvendo, um abraço e até a próxima!

---

← [Aliases em SQL](../m06-joins-e-aliases/da38-m06-a03-aliases-em-sql.md) · [Resolução de Joins – Parte 1](../m06-joins-e-aliases/da38-m06-a05-resolucao-de-joins-parte-1.md) →
