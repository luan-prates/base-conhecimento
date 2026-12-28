---
tipo: aula
curso: "Analista de Dados"
disciplina: "SQL na prática: domine bancos de dados PostgreSQL e pgAdmin"
modulo: "Acesso de dados"
aula: 2
titulo: "Desafios de solicitação"
duracao: "05:48"
status: transcrita
conteudo_id: 849
video_id: "a5b4f46b-40d7-427e-a92d-4fdfd2e131d5"
temas: []
---

# Desafios de solicitação

[Analista de Dados](../../00-analista-de-dados.md) › [SQL na prática: domine bancos de dados PostgreSQL e pgAdmin](../da38-sql-na-pratica-domine-bancos-de-dados.md) › [Acesso de dados](da38-m04-acesso-de-dados.md)

← [Acessando os Dados](../m04-acesso-de-dados/da38-m04-a01-acessando-os-dados.md) · [Solução dos desafios](../m04-acesso-de-dados/da38-m04-a03-solucao-dos-desafios.md) →

Material: <https://drive.google.com/drive/folders/1gLhyMiPEVr5q8lPBFwGT3rDRnJyp4KJD?usp=sharing>

## Transcrição

**[00:00]** Fala pessoal, sejam bem-vindos a mais uma aula do nosso curso de SQL. Nessa aula em específico, como eu falei pra vocês, a gente vai ter a nossa aula de desafios. Finalmente chegamos aqui. E eu encorajo vocês, como eu disse na aula anterior, a tentarem resolver por si só. Se não, consultem o material e se não, pesquisem na internet. Porque é muito importante que vocês tenham essa autonomia pra resolução de problemas. Como foi configurado anteriormente, a gente vai utilizar o PGAdmin pra consumir os dados que a gente inseriu. E tem o passo a passo também nas aulas anteriores pra configurar o emulador, caso você não tenha configurado. Pra começar a trabalhar, a gente vai trabalhar com a tabela que a gente testou na aula anterior, que é a CustomerStat. Ela tem essas colunas aqui. CustomerId, CustomerName, ContactName, Address, City, PostalCodeCount.

**[00:45]** Id do consumidor, nome do consumidor, nome de contato do consumidor. Inclusive, não fazia sentido o nome do consumidor ser Rodrigo, o contato ser João, enfim. Não sei o que eu pensei. Endereço, cidade, código postal e país. Os dados da nossa base estão em inglês, então vocês não vão achar nenhum Rodrigo, João, Pedro, Carlos que moram em Porto Alegre. Mas enfim. Então vamos pras perguntas. As únicas duas coisas que eu gostaria de reforçar. Que eu acho que vocês podem cair nesses erros com alguma frequência. Primeiro, não esqueçam de, quando vocês forem selecionar alguma coisa, utilizar public. Pra acessarem o nome da tabela. No caso vai ser Customers, então vocês provavelmente vão começar sempre com essa linha aqui. E talvez mudando esse asterisco, só dando uma dica de início.

**[01:32]** E o outro ponto é, não esqueçam que nomes de tabelas e colunas vocês vão usar aspas duplas. Que fica em cima do teclado. Se vocês tem o teclado tradicional, fica aqui em cima. E apertando shift. E valores específicos, como se você quer pesquisar sobre um país ou sobre um nome específico, é uma aspa simples. Então você não precisa clicar shift, só clica no botãozinho aqui de cima. Dito tudo isso, vamos direto pras perguntas. Então eu vou passar pelas perguntas, vou dar mais ou menos umas pistas pra vocês. E vocês vão tentando resolver. O que eu recomendo pra vocês? Primeiro, tenham essa apostila aberta pra vocês poderem ler as perguntas também. E segundo, leiam pergunta por pergunta. É ruim você ler todas as perguntas e depois tentar resolver.

**[02:17]** Porque parece que é muita coisa, mas não é. Então vamos lá. Vou dar um zoom aqui melhor. Dei zoom demais. Mas enfim. Vamos lá. Um. Como você seleciona todas as colunas da tabela Customers? Então isso é uma das primeiras coisas que a gente aprendeu na aula anterior. É como selecionar todas as colunas de uma tabela. Lembrem do public. Lembrem de quais são a seleção de colunas. Se vocês precisam especificar as colunas, se tem alguma outra maneira de selecionar. Dois. Como mostrar apenas o Customer Name e City da tabela Customers? Então a gente vai selecionar de novo o Customers e a gente vai ter algum filtro. Talvez não um filtro como um WHERE ou algum GROUP BY, mas um filtro de colunas. Três.

**[03:03]** Como encontrar clientes na tabela Customers que estão localizados no país Germany? Ou seja, lembrando que os termos estão em inglês. Então vocês vão ter que usar a coluna COUNTRY, que significa país. E pesquisar pela Alemanha, que está escrita como Germany. Quatro. Como listar clientes da tabela Customers com Customer ID menor ou igual a 5? Isso eu não ensinei para vocês. Vamos fazer comparações numéricas. Mas lembrem dos símbolos de Python. Lembrem dos símbolos de programação. Se vocês já fizeram algum cursinho de programação de comparativos e tudo mais. Que vocês vão conseguir chegar nessa conclusão. Então a gente vai estar comparando agora a nossa coluna Customer ID com um número. Beleza? Cinco. Como selecionar clientes da Germany, da Alemanha, que também estão na cidade de Berlim?

**[03:52]** Beleza? Então, essa questão específica tem duas maneiras de tu fazer. Tem a primeira e a segunda e eu não vou falar a nenhuma. Mas elas são bem intuitivas e eu sei que vocês vão chegar nessa conclusão. Espero que vocês botem as soluções dessas questões aqui nos comentários para a gente ir debatendo sobre. Seis. Quais são os títulos de contato únicos dos clientes da Germany? Então assim. Títulos de contatos únicos. Títulos de contatos são os Contact Names. Ou seja, vocês vão estar trabalhando com a coluna Contact Name. E quando eu falo título de contato único, vocês vão ter que lembrar da nossa aula anterior. Quando eu apresentei o Select para vocês, tinha alguma variável.

**[04:37]** Alguma variável não. Tinha alguma variante do Select que ela te permitia fazer Queries exclusivas. E é disso que a gente está falando. Então testem a sintaxe. Testem como ela se comporta para a gente falar apenas dos nossos compradores que vêm da Alemanha. E na última questão, eu quero que vocês retornem apenas os cinco primeiros registros da tabela Customer. Isso foi abordado bem recentemente. Então, zero dicas para vocês. Então pessoal, na próxima aula eu vou fazer todos esses desafios com vocês passo a passo. Eu vou explicar a linha de raciocínio. E espero que vocês tenham conseguido fazer. O que eu encorajo para vocês? Deixem aqui nos comentários as soluções dos desafios que vocês fizeram. Talvez escolham um que foi mais desafiador para vocês. Expliquem a linha de raciocínio. Que eu, como professor da Zimov, e alguns outros professores que também tem proficiência SQL.

**[05:22]** Vão estar nos comentários, conversando com vocês. Trocando alguma ideia sobre como vocês resolveram esses exercícios. Então, muito obrigado a quem acompanhou até aqui. Boa sorte nos exercícios. Eu sei que vocês tem mais do que a capacidade de resolver esses sete exercícios. Os exercícios podem parecer um pouquinho repetitivos. Mas eu botei até para a gente exercitar a sintaxe. Para a gente lembrar o que a gente viu e o que a gente não viu. Então, muito obrigado. E até a próxima aula onde eu resolvo tudo com vocês. Valeu!

---

← [Acessando os Dados](../m04-acesso-de-dados/da38-m04-a01-acessando-os-dados.md) · [Solução dos desafios](../m04-acesso-de-dados/da38-m04-a03-solucao-dos-desafios.md) →
