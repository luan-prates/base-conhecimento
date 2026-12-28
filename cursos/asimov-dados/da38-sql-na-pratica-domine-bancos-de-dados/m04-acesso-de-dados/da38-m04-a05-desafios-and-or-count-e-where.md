---
tipo: aula
curso: "Analista de Dados"
disciplina: "SQL na prática: domine bancos de dados PostgreSQL e pgAdmin"
modulo: "Acesso de dados"
aula: 5
titulo: "Desafios AND, OR, COUNT e WHERE"
duracao: "04:10"
status: transcrita
conteudo_id: 846
video_id: "700c69ea-1b1c-4a87-bfaa-0207ff8d9198"
temas: []
---

# Desafios AND, OR, COUNT e WHERE

[Analista de Dados](../../00-analista-de-dados.md) › [SQL na prática: domine bancos de dados PostgreSQL e pgAdmin](../da38-sql-na-pratica-domine-bancos-de-dados.md) › [Acesso de dados](da38-m04-acesso-de-dados.md)

← [Novas Keywords de Filtro](../m04-acesso-de-dados/da38-m04-a04-novas-keywords-de-filtro.md) · [Solução de Desafios – Parte 2](../m04-acesso-de-dados/da38-m04-a06-solucao-de-desafios-parte-2.md) →

Material: <https://drive.google.com/drive/folders/1gLhyMiPEVr5q8lPBFwGT3rDRnJyp4KJD?usp=sharing>

## Transcrição

**[00:00]** Sejam bem-vindos a mais uma aula do nosso curso de SQL. Nessa aula a gente vai ter o nosso segundo desafio, tá? Ele vai ser relativamente mais curto e é mais para reforçar a sintaxe, tá? Porque eu acredito que ele esteja relativamente fácil se vocês já entenderam os conceitos anteriores. Então, nesse desafio, eu vou querer que vocês apliquem o que vocês aprenderam com operadores lógicos quando eu trato de AND, OR e COUNT, tá? Então, sem mais enrolação, eu vou passar as perguntas para vocês a gente vai pensar um pouquinho sobre em cima delas e na sequência, na aula mais para frente, eu vou resolver elas aqui com vocês, tá? Então, o que eu encorajo vocês a fazer? Abram o PGAdmin de vocês, tenham tudo limpo, uma folha do lado tentem fazer, realmente tentem fazer, pesquisem na internet. Não pesquisem na internet o problema pronto, obviamente, ou no chat APT mas tentem fazer, vão atrás do conteúdo.

**[00:49]** Caso não consigam, compartilhem suas ideias aqui nos comentários compartilhem também as suas soluções para que o resto da comunidade aqui das Imóveis Academy também possa ver. Nós, como professores, a gente vai estar de olho também tanto nas soluções quanto nos questionamentos de vocês nos comentários para que a gente tenha uma troca bem interativa, tá bem? Questão número 1, primeira questão. Selecione todos os clientes que estão localizados em Rio de Janeiro ou em São Paulo. Tá bem? Primeira coisa que eu quero falar para vocês sobre essa questão tenham bastante cuidado com essa questão, ela é uma questão que ela é... Ela tem sua pegadinha, mas eu acho que vocês vão achar ela da maneira mais... Se vocês pensarem com ela com calma, com bastante carinho, vocês vão achar a resolução. Ela não é tão simples quanto parece, ela não é tão direta quanto parece, então utilizem um pouquinho do conhecimento de vocês um pouquinho da malandragem de jogo de cintura para resolver ela, tá bem?

**[01:39]** Questão 2, selecione o nome do cliente, o nome de contato e a cidade para todos os clientes que não estão no Brasil, tá bem? Então, o que eu quero só mostrar aqui para vocês, tá? Então, a gente está falando ainda da tabela de customers, tá? Eu vou olhar os nossos dados, eu vou olhar só as primeiras rows. Então, só recapitular para vocês, tá? Então, aqui ele pede o nome do cliente, o nome do contato e a cidade, tá? Então, o nome do cliente é CustomerName, o nome do contato é ContactName e a cidade está sendo marcada por City, tá? Então, vocês vão estar fazendo um filtro no counter porque a gente não quer o país Brasil, tá bem? Então, só estou recapitulando os nomes das colunas para que, sei lá talvez o pessoal não tenha a interpretação em inglês, isso não é um problema, tá?

**[02:26]** Então, estou recapitulando aqui para a gente ter o negócio mais didático possível, tá bem? Então, como vocês podem ver aqui, a gente está selecionando colunas para uma condição específica, tá bem? Terceira questão, liste os países com pelo menos um cliente e ordene alfabeticamente, beleza? E quarta questão, selecione o nome do cliente e a cidade para todos os clientes cujo nome do contato é John Doe, bem específico, mas tudo bem. Então, a gente vai selecionar aqui colunas específicas para todos os clientes cuja uma condição específica, tá bem? Então, lembrando, resolvam, deixem aqui nos comentários, vão atrás das soluções, tá?

**[03:14]** Porque é muito fácil, uma das coisas que eu mais aprendi programando é muito fácil de você simplesmente ver a solução quando ela está logo na próxima página ou no próximo vídeo, tanto faz. É importante vocês baterem de cabeça um pouquinho no conteúdo primeiro para formalizar a sintaxe na cabeça de vocês. É óbvio que quando vocês estiverem trabalhando num projeto profissional vai ter chat IPT, vai ter Google, vai ter tudo, tá? E eu não estou encorajando vocês a não usar essas duas ferramentas. São ferramentas incríveis, são ferramentas de mercado e são ferramentas que aumentam a sua produtividade. Mas tem coisas que são importantes a gente marcar no nosso cérebro da melhor maneira possível para poder ganhar um pouquinho de agilidade de desenvolvimento e um pouquinho de conhecimento, né? Sei que não é legal ficar decorando as coisas, mas faz parte. Faz parte do aprendizado, faz parte do que a gente chama de inteligência hoje em dia.

**[03:59]** Então, resolvam, compartilhem com a gente as soluções, quebrem um pouquinho a cabeça e na próxima aula eu vou estar resolvendo todo esse exercício com vocês. Então, muito obrigado e até a próxima.

---

← [Novas Keywords de Filtro](../m04-acesso-de-dados/da38-m04-a04-novas-keywords-de-filtro.md) · [Solução de Desafios – Parte 2](../m04-acesso-de-dados/da38-m04-a06-solucao-de-desafios-parte-2.md) →
