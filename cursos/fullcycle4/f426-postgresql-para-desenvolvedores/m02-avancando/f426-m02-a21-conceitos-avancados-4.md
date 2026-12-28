---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "PostgreSQL para desenvolvedores"
modulo: "Avançando"
aula: 21
titulo: "Conceitos avançados 4"
duracao: "24:13"
status: transcrita
conteudo_id: 18707
video_id: "de743b64-a20e-4333-a69f-5171a934865d"
temas: []
---

# Conceitos avançados 4

[Full Cycle 4.0](../../00-full-cycle-4.md) › [PostgreSQL para desenvolvedores](../f426-postgresql-para-desenvolvedores.md) › [Avançando](f426-m02-avancando.md)

← [Conceitos avançados 3](../m02-avancando/f426-m02-a20-conceitos-avancados-3.md) · [Conceitos avançados 5](../m02-avancando/f426-m02-a22-conceitos-avancados-5.md) →

## Transcrição

**[00:00]** Bom pessoal, no último vídeo aqui a gente falou um pouquinho sobre o Full Text Search, o FTS, entender um pouco o que ele facilita, como ele facilita buscas semânticas no banco. Mas vamos aplicar isso um pouquinho mais detalhado, que eu acho que vai ser legal para entender de fato todo o potencial e toda a funcionalidade que ele oferece. No outro vídeo, a gente usou o tsVector e o tsQuery, né? E a gente usou o tsVector direto no select. Pra gente ver aqui o conceito e entender como funciona. E assim, ele funciona, mas toda vez que, se você usar o tsVector direto no select, toda vez que alguém fizer uma pesquisa, o post vai converter o texto inteiro em vetor, sabe?

**[00:54]** Vai pegar lá os radicais que a gente comentou. E vai fazer a checagem. Então, se você tiver muitos registros no banco, então se a gente escalar esse banco para 1 milhão, 2 milhões, 3 milhões de registros, isso vai virar um custo de processamento muito grande. Toda vez ele tem que converter em vetor de novo. Por isso que quando a gente vai aplicar isso no nosso dia a dia, é legal a gente profissionalizar essa busca, indexar ela. Então, vamos falar aqui sobre um pouco de indexação utilizando os vetores, tá? Vamos criar uma tabelinha para a gente começar a entender isso melhor.

**[01:40]** Vamos criar aqui uma tabela que eu vou chamar de artigos. E aí ela vai ter um id, claro, né? Vai ter o título do artigo. Título. E vai ter o corpo do artigo, né? O texto em si. Então, vai ter o título, o id, o título e o corpo. Beleza? Opa, texto não existe. Claro, né? Porque é text. Texto não existe. Bom, tá criada a tabela. Vamos inserir agora uns artigos aqui na nossa tabela de artigos. Pra gente ter dados pra trabalhar. Insert into artigos. Vou colocar título e corpo.

**[02:28]** E os valores. Vamos lá. O primeiro artigo vai ser Postgres Postgres avançado. Sei lá. E aí o conteúdo vai ser esse banco de dados relacional. É incrível. Um artigo bem pequenininho. Mas tá aí o artigo. Vamos colocar mais um artigo aqui. Esse vai ser dicas de SQL. Só que esse não vai ter corpo.

**[03:13]** Não está escrito ainda. Está registrado, mas não está escrito. Vamos pôr mais um aqui, só para ter três. Guia de banco de dados. E esse aqui vai ser banco de dados. essencial para sistemas modernos. Pronto, o artigo pequenininho também. Beleza, aqui a gente tem, então, vamos inserir, tá inserido, a gente tem uma tabela de artigos e ela tem três artigos. O artigo PostgreSQL avançado, o artigo Giga de SQL e o artigo Guia de Banco de Dados. Beleza, um deles não tem corpo ainda, ele tá nulo, isso é importante porque a gente vai...

**[04:05]** Vai falar aqui e a gente já vai explicar um pouquinho mais sobre isso. Bom, a primeira coisa que a gente vai ver é a gente criar um índice. Como eu falei, para você não precisar todo o select converter isso para vetor, a gente cria um índice GIN, o tipo GIN, que a gente já falou, direto na transformação. Então, desse jeito... Você já vai ganhar aqui um pouco de processamento. Vamos mostrar isso em detalhe. Primeiro vamos criar o índice. Então a gente dá um Create Index. O índice vai ser busca_artigos. Na tabela de artigos.

**[04:52]** Vai ser o índice GIN. E aí a gente faz agora o TS Vector. TS Vector para Português. Português e vou usar aqui uma expressão qual é qual é é do título e vamos colocar aqui tá certo, não tem que fazer um cortezinho aqui, mas não tem problema, vamos voltar lá para o nosso índice, então a gente criou aqui.

**[06:00]** Vamos criar o índice. Busca de índice vector. Beleza. O índice está criado. O que é legal aqui? Eu usei esse coalesce aqui, né? Se você... Por que é importante o uso do coalesce aqui? Um dos artigos tem o corpo nulo, né? Se você concatenar qualquer coisa com NULL, o resultado é sempre NULL. Então, isso quebra a indexação. O coalesce resolve esse problema, né? Então, é importante caso você... Como aquela coluna não era NOT NULL, você precisa fazer isso.

**[06:46]** Se você não tiver colunas nulas e tal, você não vai ter esse problema. Mas aqui a gente tem esse problema. É legal eu botar ela nula só para falar aqui do uso do coalesce. Certo? Então, vamos lá. Agora a gente tem que fazer uma busca, certo? Para a gente testar isso. Só que uma busca simples não adianta. A gente tem que ranquear pelo mais relevante. Igual o Google faz, né? Você vai fazer uma pesquisa, ele ranqueia os sites pelos mais relevantes que têm aquele termo que você buscou. Aqui é a mesma coisa. Se eu quero buscar a minha lista de artigos, eu quero que ele busque ranqueado. Não adianta fazer uma busca simples. Então, a gente tem que usar o TSRank. Vamos colocar aqui o TSRank, essa função aqui, ó.

**[07:33]** É uma função que o Postgres tem que faz esse ranqueamento. Vamos montar um select agora na nossa tabela que tem um índice utilizando o TSVector, utilizando o TSRank. Então a gente vai fazer aqui, ó. Select título, eu quero saber o título. E agora eu vou pedir para ele ranquear. O que eu quero que ele ranqueie? TSVector. Pesquisar Pesquisar banco pesquisando Pesquisa do usuário pesquisa no banco dentro daqueles nossos três Três artigos. Relevância.

**[09:11]** Relevância. Quero que isso seja classificado, né? De onde? Da tabela de artigos. Da onde? O TS Vector português. Tá ficando repetitivo, né? Tá ficando repetitivo. Mas vamos entender. Vocês vão entender. Vamos repetir a mesma expressão de cima. É muita coisa. Espero que eu não esteja escrevendo errado. Mas acho que vai dar certo.

**[10:03]** E aí vamos usar o nosso comparador. Português. Branco. Que eu estou pesquisando branco. Order by. Relevância. Espero que tenha dado certo. Vamos ver. Eu vou dar um select do título. Vou dar um select do título. E eu vou ranquear. Usando o teste vector português. Qual é o teste do título. Concatenado. Com o corpo. Certo. E eu quero que isso seja relevância. Então o ranking seja relevância.

**[10:57]** Da tabela de artigos. Aonde eu encontro o banco. Deve estar certo. Vamos lá. Pen2 não existe. Realmente Pen2 não existe. É Plen2. Escrevi os dois errados. Plen2. Vamos escrever o outro aqui também. Certo. Beleza. A gente tem aqui então a busca, o score matemático aqui da relevância. Se um texto repete mais a palavra banco, ele sobe na relevância.

**[11:42]** Então quanto mais vezes ele tiver banco dentro do texto, mais relevante ele vai ser para a nossa pesquisa. Legal. A gente tem um problema aqui, né? Eu acho que deu pra entender qual é o problema. Olha esse select. A gente teve que repetir praticamente três vezes a nossa expressão aqui, gigantesca. Isso é ruim de ler, é difícil de manter. Se a gente mudar alguma forma que vai gerar outro vetor, a gente tem que alterar em todos os lugares. Fica uma coisa confusa, né? Como que a gente... Então resolve isso, como que a gente deixa isso mais elegante, mais sério para essas buscas ficarem mais eficientes, mais fáceis de fazer manutenção e ficar uma coisa mais estruturada.

**[12:39]** Um dos jeitos que a gente pode fazer isso, que é muito legal, é usando uma coluna gerada. Uma coluna que vai gravar esses vetores aí que a gente comentou. Então, vamos fazer isso. Vamos alterar a nossa tabela. Vamos alterar a tabela certinho. Vamos adicionar uma coluna. E essa coluna vai ser um vetor de busca. E vai ser um ts_vector. Então, a gente vai adicionar a coluna vetor busca. E ela vai ser uma coluna gerada. Uma coluna gerada. Então, ela vai ser um generated always as.

**[13:26]** E agora, a gente põe a nossa expressão. O ts_vector. A expressão que a gente já escreveu aqui. Várias vezes. Aí vai ser o título. Lembra, a gente tem que usar o coalesce porque a gente tem colunas nulas. E aí, se não, ele vai concatenar nulo com nulo. Sempre vai dar nulo. Corpo. E a gente tem que colocar aqui esse storage. Vamos ver se está certo. Então, alter table artigos é add column vetor_busca no ts_vector que é Gerado sempre como um ts_vector. Tá? Beleza.

**[14:27]** Então, beleza. A tabela foi alterada. Agora a gente tem que criar de novo o nosso índice usando essa coluna gerada. Então a gente dá um create index. Então tá aí. A gente tem agora um índice criado em cima do nosso vetor. Vamos ver a mesma query que a gente fez antes, só que de um jeito... mais bonito vamos dar um select eu quero saber o título e eu quero que seja ranqueado só que agora ó eu quero que olha o vetor busca vamos pôr o test_pair que é o que eu quero buscar eu quero buscar em português e eu quero buscar a palavra banco isso como relevância da tabela de artigos onde o vetor busca vai ser comparado com a minha busca. Olha

**[16:13]** como ficou mais limpo. A gente tem um código mais elegante, a gente tem melhor legibilidade, melhor manutenção e a performance muito boa graças ao índice GIN que a gente criou. Então, eu estou fazendo a mesma busca de antes. Só que sem precisar ficar digitando aqui o meu vetor toda vez. Eu fiz uma coluna gerada, que toda vez vai ser isso. Quando eu fizer uma busca, eu posso buscar direto por ela. E o que faltou aqui? Faltou algum... Espera aí que faltou algum. Vou fechar algum negócio aqui que eu deixei aberto. Vamos ver se eu abri tudo.

**[17:01]** TSRank está aberto. A importação diz banco. Aqui tem que fechar mais um. O que está faltando? O que tá faltando agora Tá certo, beleza. Faltava, faltando fechar ali, né? Sintaxe acontece, então a gente fez uma busca muito mais limpa, né? Ficou muito mais fácil de ler, muito melhor de navegar e a gente consegue ver se essa aplicação, nessa aplicabilidade aqui do teste aqui, o teste query e do teste vetor, muito, muito mais, né? estruturada, muito mais completa. Como eu falei, aqui é pra gente ter uma ideia de até onde isso pode ir, tá, pessoal?

**[17:51]** Claro, aqui o curso é introdutório, não é pra gente aprofundar e nem conseguir entender tudo isso aqui nos mínimos detalhes. Eu acho que é só pra dar um gás aqui, o quão longe vocês podem ir utilizando as ferramentas que o próprio Postgres oferece, tá? A gente pode até fazer mais uma coisinha aqui pra ficar mais legal. Que a gente pode dar peso pra nossa busca aqui. Quer ver? Vamos fazer de novo aqui. Vamos alterar. Vamos alterar nossa tabela. E vamos remover a coluna que a gente criou aqui. Vamos remover a coluna vetor busca. Beleza. E agora vamos criar de novo ela. Vamos escrever.

**[18:40]** Vamos pegar aqui o ALTER TABLE que a gente tinha posto. Ó. Vai ser praticamente igual, só que o que a gente vai mudar aqui? O GENERATED ALWAYS AS, a gente vai colocar uma expressão nova aqui, que é a SET WEIGHT. Com isso, eu vou colocar peso em cada uma. Das minhas, das minhas colunas. Então, por exemplo, eu quero que o título seja, o título seja, vamos colocar, será que eu quero que o título seja?

**[19:29]** Eu acho que sim, né? Então, vamos lá, SET WEIGHT TO, ETS VECTOR, abre, Português, COALESCE, título, fecha, fecha, e aí aqui a gente vai pôr o A. Beleza. Fecha. Beleza. E aqui. No No corpo. SET WEIGHT. Vamos apagar isso aqui. Vai precisar. Qual é esse corpo? Fecha. Fecha. Uma vírgula, B.

**[20:17]** B. A gente, fecha aqui. Beleza. O que eu fiz errado aqui? É a sintaxe próxima a B. E a sintaxe próxima a B. Tem que ter essa vírgula aqui também, né? E a sintaxe próxima a B. O que eu fiz errado aqui, pessoal? Vamos ver. ALTER TABLE artigos. ADD COLUMN vetor busca. TS VECTOR. GENERATED ALWAYS AS. Abre. Pô, tá fácil, o que eu errei? Tá fácil, o que eu errei, né? Eu esqueci de pôr o SET WEIGHT aqui.

**[21:14]** Acontece. A gente às vezes deixa passar as coisas. Vamos escrever de novo aqui o final, pra ficar bonito, vai. Tá bagunçado. Set to 8, abre. To psVector, abre. Português, corpo, deixa. Põe aqui o B. Aí, agora tá certo. Só escrever certo que dá certo, né?

**[22:06]** E aí a gente cria o índice de novo aqui. Create index. Vx. Artigos. Artigos. Vector. Artigos. Vector. Busca. Busca. Beleza. Índice criado. Desse jeito, o que acontece? Agora o título tem um peso maior do que o corpo. Que é exatamente o que o Google faz, como eu falei antes, né? Então, assim, desse jeito, a gente consegue, quando eu vou fazer uma busca, como a gente fez antes, né? Usando a palavra banco, se o título tiver mais...

**[22:58]** O título vai ter mais peso na relevância do que a quantidade de vezes que está escrito banco dentro de um artigo. Então, por exemplo, se você tem um artigo post, por exemplo, avançado. que dentro está escrito banco, e você tem o guia banco de dados, o guia banco de dados vai ser mais relevante que o post que já é lançado, porque tem banco no título. Esse é só um exemplo aqui, tá? Aqui, pessoal, é legal, como eu falei, para vocês verem todas essas capacidades, porque assim, aqui você praticamente constrói um motor de busca com indexação profissional, com ranking matemático, totalmente dentro do banco de dados. Sem utilizar uma ferramenta externa como Elasticsearch, por exemplo.

**[23:44]** Então é legal para vocês terem uma ideia de tudo que a ferramenta é capaz, de tudo que a gente pode fazer aqui. É um tema mais avançado, mas como eu falei, é para dar esse gás para vocês verem até onde vocês conseguem ir, como ir, e aí continuar avançando nos estudos e se tornarem cada vez melhores e profissionais na utilização de um banco de dados. Certo? Bom pessoal, era isso. Muito obrigado pelo tempo de vocês, bons estudos para vocês e até a próxima.

---

← [Conceitos avançados 3](../m02-avancando/f426-m02-a20-conceitos-avancados-3.md) · [Conceitos avançados 5](../m02-avancando/f426-m02-a22-conceitos-avancados-5.md) →
