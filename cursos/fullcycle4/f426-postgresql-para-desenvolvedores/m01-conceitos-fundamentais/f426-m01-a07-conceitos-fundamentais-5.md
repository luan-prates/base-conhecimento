---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "PostgreSQL para desenvolvedores"
modulo: "Conceitos fundamentais"
aula: 7
titulo: "Conceitos fundamentais 5"
duracao: "08:15"
status: transcrita
conteudo_id: 18687
video_id: "6478feb2-62b8-42a2-935b-7f4ad8ae1566"
temas: []
---

# Conceitos fundamentais 5

[Full Cycle 4.0](../../00-full-cycle-4.md) › [PostgreSQL para desenvolvedores](../f426-postgresql-para-desenvolvedores.md) › [Conceitos fundamentais](f426-m01-conceitos-fundamentais.md)

← [Conceitos fundamentais 4](../m01-conceitos-fundamentais/f426-m01-a06-conceitos-fundamentais-4.md) · [Arquitetura e MVCC](../m01-conceitos-fundamentais/f426-m01-a08-arquitetura-e-mvcc.md) →

## Transcrição

**[00:00]** Vamos lá, gente. Então, para a gente encerrar aqui essa primeira parte de nivelamento, vamos falar um pouco sobre paginação. Paginação é um tema que todo desenvolvedor adora debater, né? Mas vamos lá, gente. Um fato aqui. Nenhum sistema sobrevive a um SELECT asterisco sem limite em uma tabela grande. Não tem como. Se você tem tabelas, e eu tô falando de tabelas enormes aqui, tabelas com bilhões de linhas, talvez. Se você, até menor, né? Se você tenta dar um SELECT de 10 milhões de linhas, você satura o I/O do disco. Essa é a verdade. Você satura o barramento de rede.

**[00:48]** Vai muito além do software, né? Você toma um out of memory no seu backend. Tem diversos problemas que podem acontecer. Quando escapa aqui um SELECT asterisco em tabelas muito, muito grandes. Então, para isso, é muito importante você paginar dados. Você precisa paginar os dados. E existem duas formas de paginar dados. A forma tradicional, que eu acho que todo mundo usa, que é um jeito comum de se paginar. E tem um outro jeito que é baseado em cursores. E aí, geralmente, empresas grandes utilizam isso, ou com dados, muita quantidade de dados muito grande, utilizam cursores para paginação.

**[01:37]** A forma que a gente aprende nos tutoriais básicos, comuns, que não está errado, é usar o LIMIT e o OFFSET. Vamos lá. Quero a primeira página com 10 itens, ou seja... Só vai vir 10 itens na primeira página. Limite 10, offset 0. Quero a terceira página. Limite 10, offset 20. Porque eu pulei 20. Então eu estou vendo aqui do 21 até o 30. Isso funciona muito bem. Isso funciona maravilhosamente bem para tabelas pequenas. Como que o banco processa limite e offset por baixo?

**[02:28]** Como que isso acontece de fato? O Postgres, ele não tem um índice mágico que diz onde está a linha de número 1 milhão, né? Ele não tem lá, ah, eu quero ver o offset, ele não vai saber qual é exatamente a linha 1 milhão. Quando você manda um offset 100 mil, limite 10, o Postgres literalmente, tá? Isso aqui é exatamente como ele funciona. Ele vai no disco, ele lê 100 mil linhas pra memória. processa 100 mil linhas, joga todas elas fora e te entrega as próximas 10. Ou seja, quanto mais longe você quer chegar na tabela, então você tem a tabela com 1 milhão que eu falei, você quer ler lá a linha 950 mil.

**[03:21]** Quanto mais longe, mais memória, mais disco o banco de dados consome para jogar a informação fora. E não vai ser útil para o seu processamento. Isso é um desperdício monstruoso, né? De CPU, de memória e tudo mais. É legal a gente até ver isso aqui, né? Quando você entra no Google, As páginas param, né? Na 10 ou 20, eu não me lembro. Porque elas limitam o offset para proteger a infraestrutura. Exatamente isso. Mas aí você fala assim, pô, como que então, sei lá, o Instagram, o Twitter, o TikTok...

**[04:12]** Como que eles me entregam um scroll infinito? Certo? Você vai rolando e nunca termina. Você sempre vai continuar fazendo esse scroll infinito. Porque eles não usam offset. Certo? Então eles não têm esse problema aqui. Que na página 1, 0 linhas descartadas. E na página 100 mil, 2 milhões de linhas descartadas. Eles não têm esse problema. Por que eles não têm esse problema? Porque eles não usam o offset. Eles usam uma outra coisa que se chama Keyset Pagination. Que é o cursor que eu comentei. Certo? Imagina assim, você está lendo um dicionário.

**[05:00]** Acho que o dicionário... Ninguém lê dicionário, né? Mas eu acho que é um bom exemplo pelo tamanho. Você parou de ler o dicionário e fechou. Certo? Se a gente for fazer uma analogia, o offset você teria que abrir o dicionário da primeira página. E começar a olhar todas as palavras que você já leu até chegar à palavra que você estava. Isso é o offset. O cursor é você colocar o marcador de página na palavra que você parou. Ou seja, quando você volta, você não lê desde a primeira página de novo. Você já abre direto onde você marcou. No SQL, em vez de offset, você passa a última linha que você viu. Então, por exemplo, o RID maior que 1500, por exemplo.

**[05:51]** E aí, com isso, o posto pega o índice da árvore B lá do banco, do ID, e cai instantaneamente na linha 1500, em fração de milissegundos. Ele lê apenas, se você pôr lá limite 10, ele vai ler só os próximos 10 blocos. Então, a performance... ela é linear e ultra rápida, não importa se você está na página 1 ou na página 1 milhão, entendeu? Porque você vai passar no seu select o ID da linha que você parou, perfeito? Então, vamos lá, de novo a relação, né? Em vez de eu pular 100 mil linhas lendo da 1 até 100 mil, eu já vou direto para a linha certa passando isso no meu... no meu select, o RID maior que 1500, por exemplo, que a gente usou aqui.

**[06:52]** Então, isso aqui fecha mais ou menos um pouco esse módulo de nivelamento, tá? A diferença aqui de offset e de cursor. Para a gente entender que quando a gente escala o offset, ele não fica tão performático, não fica tão legal. Muito bom. A gente passou aqui então, ó, por tipo, por, vamos lá, custo de data, string, quando usar numeric, quando não usar numeric, quando usar text, baixar, checks, constraints. Isso aqui que a gente falou já é a base para você estar pensando como um arquiteto de banco de dados, modelagem de banco de dados. E agora sim a gente consegue entrar um pouco mais e detalhar um pouco mais das qualidades das ferramentas do Postgres mesmo, como o MVCC.

**[07:45]** Tipagem complexa e tudo mais, certo? Então nos próximos vídeos a gente vai entrar um pouco mais do que foge do geral de bancos e básico aqui de tipagem, por exemplo, ou constraints e a gente vai entrar em ferramentas e características específicas aqui do Postgres que fazem, que trazem um diferencial para a aplicação dele no dia a dia, certo? Então pessoal, até o próximo módulo aqui.

---

← [Conceitos fundamentais 4](../m01-conceitos-fundamentais/f426-m01-a06-conceitos-fundamentais-4.md) · [Arquitetura e MVCC](../m01-conceitos-fundamentais/f426-m01-a08-arquitetura-e-mvcc.md) →
