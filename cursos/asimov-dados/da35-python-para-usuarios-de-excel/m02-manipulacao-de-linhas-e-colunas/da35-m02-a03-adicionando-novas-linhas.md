---
tipo: aula
curso: "Analista de Dados"
disciplina: "Python para Usuários de Excel"
modulo: "Manipulação de linhas e colunas"
aula: 3
titulo: "Adicionando novas linhas"
duracao: "06:02"
status: transcrita
conteudo_id: 1202
video_id: "206b5e11-5af1-4395-8bb4-3fd7565a968e"
temas: []
---

# Adicionando novas linhas

[Analista de Dados](../../00-analista-de-dados.md) › [Python para Usuários de Excel](../da35-python-para-usuarios-de-excel.md) › [Manipulação de linhas e colunas](da35-m02-manipulacao-de-linhas-e-colunas.md)

← [Adicionando novas colunas](../m02-manipulacao-de-linhas-e-colunas/da35-m02-a02-adicionando-novas-colunas.md) · [Miniprojeto 02 – Seleção de colunas e filtro de linhas](../m02-manipulacao-de-linhas-e-colunas/da35-m02-a04-miniprojeto-02-selecao-de-colunas-e-filtro-de.md) →

Material: <https://drive.google.com/file/d/1i3JCUGgg6AHPfKqqAEPEoT0aRP39kJ_x/view?usp=sharing>

## Transcrição

**[00:00]** Bem-vindos a mais uma aula aqui do nosso curso. Essa é a aula 8 e a gente vai tratar do assunto de adicionar novas linhas, novas observações à nossa tabela. A gente acabou de aprender como adicionar colunas e adicionar as linhas. Eu acho que é o último grande passo para quando a gente quiser adicionar novos dados à nossa tabela. Então vamos ver como é que a gente faz isso. Primeiro, gente, eu vou copiar aqueles dados lá que eu estou escrevendo em todas as aulas, que é a mesma coisa. Bom, vocês já sabem. Nome, sobrenome, idade, atual. Nem vou falar mais sobre esses dados, é sempre a mesma coisa. Digamos que eu queira... já tinha esses dados aqui, prontinho. Esqueci. Ih, esqueci de uma pessoa. Como é que eu faço para adicionar uma nova observação?

**[00:47]** Uma nova pessoa, no caso dessa tabela. Uma forma é... Usando o ponto lock. Vocês se lembram do ponto lock? A gente utilizava ele para filtrar algumas linhas, ele também pode ser utilizado para adicionar novas linhas. Então vamos lá, eu quero adicionar a Roberta, o nome dela é de Souza. E vamos ver o que ela tem, não sei qual a idade da Roberta hoje. E vamos ver o nosso DataFrame. Tcharam! Está a Roberta adicionada ao nosso DataFrame. Mas tem uma impressão meio estranha aqui no meio, né? Ninguém me perguntou isso, gente. Pô, gente, perguntar aí, ficaram com dúvida, tem que falar.

**[01:37]** O que é esse len de def? O len é como é que a gente vê o tamanho de alguma variável que ela é iterável, né? Então, por exemplo, se eu tenho uma string aqui, o len vai ser o tamanho dessa string, no caso ela tem 9 caracteres. Se eu tiver uma lista, um, dois, três, o len vai ser o tamanho dessa lista, quantos valores tem dentro dessa lista, no caso aqui quatro. O que é o len de def, o DataFrame que eu tinha? É quantas linhas tem esse DataFrame, no caso agora ela tem nove, originalmente tinha oito, mas eu adicionei a Roberta. Então o que eu estou fazendo? Eu estou falando pra ele, adicione no índice len de def, no caso aqui era oito, no índice oito, adiciona essa lista aqui.

**[02:32]** Eu vou mostrar isso, então, sempre que eu fizer com o len de def e meus índices ainda tiverem os índices padrão, que é 0, 1, 2, 3, 4, 5, eu posso utilizar dessa forma aqui. Mas, eu poderia também muito bem ter feito diretamente aqui. Eu sei que o meu DataFrame agora tem nove linhas, então eu posso colocar só um 9 aqui, não vai dar diferença nenhuma. Vou adicionar a Roberta de novo, Roberta foi duplicada e agora está no 9 também. Mesma coisa, mas o len de def acaba facilitando caso o seu índice ainda seja padrão. E de novo, só pra reforçar isso, eu poderia colocar qualquer nome desse índice e ele funcionaria perfeitamente, então realmente é o nome do índice que eu quero.

**[03:27]** Beleza gente? Espero que tenham entendido. Outra forma então de adicionar novas linhas ao nosso DataFrame é com o pd.concat, que é uma função do pandas e é a forma, acredito eu, que eu mais utilizo. Então está aqui, são aqueles mesmos dados que a gente tinha anteriormente, e agora o que eu vou fazer? Eu vou criar um DataFrame com os dados da Roberta. Então, com o data2 igual nome, Roberta, sobrenome, de Souza, idade atual Não lembro como tinha colocado antes, 6? Talvez seja 6, e vou criar um df2, que é o pd.dataframe, e aqui vocês podem ver o df2.

**[04:40]** Então o DataFrame agora com só o valor da Roberta. Como é que eu faço pra unir, e ao unir o df com o df2, eu estaria adicionando uma linha ao df? Eu uso o pd.concat, então eu vou dizer que o novo valor de df é pd.concat, e aqui o concat precisa de uma lista de DataFrames, então vai ser quais DataFrames eu vou juntar? O df com o df2. E está aqui, já conseguimos colocar o nome da Roberta lá no final. A gente pode fazer também, outra forma, pra que o índice fique certinho, o índice já fique automaticamente corrigido, a gente pode colocar ignoreIndexIgualToTrue. E vocês podem ver que agora já ficou com o 8 no número da Roberta, o que ele fez?

**[05:44]** Ele ignorou os índices do df e do df2 e recolocou os índices do 0 ao 8, ou seja, recolocou os índices da maneira default. Espero que vocês tenham gostado, é uma aula breve essa, mas bem importante também pessoal. Muito obrigado e até a próxima aula.

---

← [Adicionando novas colunas](../m02-manipulacao-de-linhas-e-colunas/da35-m02-a02-adicionando-novas-colunas.md) · [Miniprojeto 02 – Seleção de colunas e filtro de linhas](../m02-manipulacao-de-linhas-e-colunas/da35-m02-a04-miniprojeto-02-selecao-de-colunas-e-filtro-de.md) →
