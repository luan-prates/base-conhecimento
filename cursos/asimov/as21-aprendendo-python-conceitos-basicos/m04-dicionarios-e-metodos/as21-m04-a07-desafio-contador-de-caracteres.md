---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Aprendendo Python: Conceitos Básicos"
modulo: "Dicionários e métodos"
aula: 7
titulo: "Desafio – contador de caracteres"
duracao: "06:32"
status: transcrita
conteudo_id: 1459
video_id: "e42f6a66-fde5-4245-9bbc-0fd4a1f536cd"
temas: []
---

# Desafio – contador de caracteres

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Aprendendo Python: Conceitos Básicos](../as21-aprendendo-python-conceitos-basicos.md) › [Dicionários e métodos](as21-m04-dicionarios-e-metodos.md)

← [Métodos de listas e tuplas](../m04-dicionarios-e-metodos/as21-m04-a06-metodos-de-listas-e-tuplas.md) · [Desafio – jogo dos estados](../m04-dicionarios-e-metodos/as21-m04-a08-desafio-jogo-dos-estados.md) →

Material: <https://drive.google.com/file/d/1oZwIEIHWJmmrgWn85AOYGhsd9M4pR-yp/view?usp=drive_link>

## Transcrição

**[00:00]** Bom, vamos agora então para o primeiro desafio, onde a gente vai usar todos os conhecimentos que a gente teve até aqui, incluindo métodos, mas englobando tudo o que a gente aprendeu no curso. O desafio é o seguinte, a gente vai criar um código que vai contar o número de vogais de um bloco de texto qualquer. Esse bloco tem que desconsiderar letras maiúsculas ou minúsculas, ou seja, a letra minúscula ou maiúscula vai contar da mesma forma, então a gente desconsidera se ela for maiúscula ou minúscula. E o texto pode estar colado diretamente com um string no código. Aqui eu já deixei um texto para vocês, isso daqui na verdade é um string bem longo, mas como ele está escrito tudo em um mesmo parágrafo, ele não tem espaçamento entre, então são 1, 2, 3, 4 parágrafos que estão representados aqui assim. E só a mérito de curiosidade, esse texto que eu coloquei são os primeiros parágrafos aqui na Wikipédia, quando a gente acessa o artigo do Python, mas vocês podem substituir pelo texto que vocês quiserem.

**[00:49]** E só para comentar, vocês devem ter reparado aqui que eu botei uma coisa com esses três strings, aliás, três aspas aqui assim no começo e no final. Quando vocês quiserem definir um string que tem mais de uma linha, se eu quiser botar um string, por exemplo, Olá, e aí quero botar embaixo a palavra Mundo, se vocês derem Enter aqui vai dar um erro, ele não aceita. Mas uma forma de contornar isso é botar três aspas no começo e três aspas no final, que ele vai considerar que tudo que estiver ali dentro a gente pode dar Enter, pode escrever o que quiser que sim, que faz parte daquele string. Então isso é o chamado string multilíneas. Mas isso não é tão relevante para nós agora, a gente está querendo focar mesmo aqui no desafio, e eu vou mostrar para vocês agora o que acontece quando a gente executa, o meu código está ali embaixo, não está aparecendo na tela, mas quando eu executo ele está contando aqui cada uma das vogais que tem no código.

**[01:35]** Então esse é o desafio que vocês têm que chegar, tentem utilizar tudo o que vocês já aprenderam até aqui, não importa se vocês deixaram de usar uma coisa ou utilizaram outra coisa, o que importa é tentar chegar nesse resultado. Então é isso, para ver como é que vocês vão se virar aí nos desafios. Qualquer dúvida que vocês tiverem, vocês podem também ir comentando ou olhando os outros comentários, mas tentem resolver e depois voltem para o vídeo aqui para a gente resolver ele junto. Então tá, vamos começar a resolução do desafio. Vou dar um pouco de espaçamento aqui só para a gente ter um pouco mais de espaço. Eu vou começar então com o dicionário de vogais. Minha ideia desse dicionário é que daí eu consigo ter as chaves como cada uma das vogais e um contadorzinho como cada um dos valores. Essa não é a única forma de fazer, vocês podem pensar em outras formas de fazer, mas é a forma que eu prefiro fazer nesse exercício. Até é interessante se vocês chegarem a outra solução para a gente conseguir comparar e ver de que forma vocês conseguiram fazer.

**[02:27]** Mas aqui nesse caso, eu vou botar o dicionário com vogais, cada uma delas vai começar com zero, que seria a contagem inicial, e eu vou só copiar e colar essa linha algumas vezes aqui e trocar agora para E, I ou U. E aqui está o nosso dicionário inicial antes de começar a contagem. A mérito de curiosidade, outra forma que a gente poderia ter montado esse dicionário aqui ao invés de declarar ele dessa forma simplista, eu poderia ter feito uma coisa como vogais, dicionário vazio, e agora para cada vogal dentro desse stringzinho A, E, I ou U, então ele vai iterar sobre cada uma das vogais, eu vou fazer que o vogais desse dicionário, com aquela vogal específica que eu vou passar como chave, igual a zero. Então efetivamente, declarar dessa forma explícita, ou começar com ele vazio e preencher dessa forma aqui, eu vou chegar no mesmo lugar no final.

**[03:16]** Mas agora voltando para o desafio, vou deletar essa partezinha aqui de cima, e vou seguir agora para iterar sobre o texto. Eu tenho essa variável texto aqui dentro, está colado o texto todo que eu quero passar, então para iterar sobre o texto, eu posso passar por cada um daqueles caracteres com for loop. Então eu vou botar aqui um for loop de caractere no texto, for caractere em texto. Se o caractere for um dos caracteres que eu tenho interesse, então eu tenho que aumentar a contagem no dicionário. Como é que eu vou fazer isso? Eu posso fazer algo como caractere.upper igual a A, lembrando aqui assim várias coisas. Em primeiro lugar, por que eu estou fazendo o upper? Estou fazendo o upper para, se for um caractere minúsculo, tipo o A minúsculo aqui, ele vai contar com o A maiúsculo.

**[04:01]** Estou transformando ele para maiúsculo, estou checando para ver se ele bate com o A maiúsculo. Dessa forma eu vou contar tanto as letras que são A maiúsculas de fato, quanto as que forem minúsculas também. E se o caractere.upper for igual àquele A, então eu tenho que pegar aquele dicionário de vogais, acessar essa chave A e aumentar um para o valor dela. De novo, eu poderia fazer isso dessa forma mais extensa, que era como a gente já tinha visto antes. Vogais de A, aquela chave lá, vai ser o próprio valor que está associado mais um, ou eu posso fazer isso de forma reduzida com esse mais igual, que faz efetivamente a mesma coisa, como a gente já viu anteriormente. Então agora, se vocês pararem para pensar, toda a lógica que eu preciso ter está aqui, eu só preciso repetir essa mesma estrutura aqui assim para todos os outros caracteres que eu tenha interesse.

**[04:48]** Então eu vou botar todos eles aqui embaixo. Vocês poderiam até trocar esses ifs por elifs aqui, por exemplo, não teria problema, mas se vocês pararem para pensar, se qualquer um deles for verdade, então os outros não vão ser verdade, então não tem risco de eu executar duas vezes a mesma coisa. Isso porque eu vou trocar aqui para todas as outras letras, então E, I, O, U, e a mesma coisa dentro aqui das chaves. Lembrar de trocar aqui assim, senão eu vou estar sempre somando para a mesma chave. Então esse é o ponto mais crítico do código, a gente tem que ver para ver se a vogal que está aqui assim está batendo com a vogal que a gente está somando ali sim, mas pelo visto está tudo certo até aqui. Então, efetivamente, o código é esse, do desafio, mas a gente quer agora exibir esse resultado. Então para cada vogal e contagem dentro do nosso dicionário, lembrando agora o que eu vou fazer, eu estou já pegando a chave e o valor correspondente desse dicionário aqui, depois de ter populado ele com esses valores, e para pegar essa chave e o valor já separado nos parezinhos, eu posso usar aquele método items.

**[05:43]** Então para cada chave, para cada valor nesse dicionário .items, eu vou então printar a mensagem A, aí eu tenho que passar aqui a variável da contagem, letras, vogal, no texto. Um pouquinho estranho, conforme eu fui falando, mas a ideia é que ele vai mostrar no final A, aí um número que é assim, 3, 20, 30, letras, aí a letra que for naquele texto lá que eu estou analisando. Eu executo isso e eu tenho aquele mesmo resultado do começo que eu mostrei para vocês. Então essa é a resolução desse desafio, espero que tenha feito sentido para vocês a forma de realizar ele, mas comentem aí como é que vocês conseguiram, o que acharam do desafio, e depois vamos seguir para a próxima aula que vai ser mais um desafio.

**[06:30]** Até lá!

---

← [Métodos de listas e tuplas](../m04-dicionarios-e-metodos/as21-m04-a06-metodos-de-listas-e-tuplas.md) · [Desafio – jogo dos estados](../m04-dicionarios-e-metodos/as21-m04-a08-desafio-jogo-dos-estados.md) →
