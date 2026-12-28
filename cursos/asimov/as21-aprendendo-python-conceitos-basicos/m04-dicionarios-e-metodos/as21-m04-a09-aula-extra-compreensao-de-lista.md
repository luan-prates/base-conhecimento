---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Aprendendo Python: Conceitos Básicos"
modulo: "Dicionários e métodos"
aula: 9
titulo: "Aula extra – Compreensão de lista"
duracao: "06:31"
status: transcrita
conteudo_id: 938
video_id: "b5f71f53-9caa-47c3-8058-7f4057a137d7"
temas: []
---

# Aula extra – Compreensão de lista

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Aprendendo Python: Conceitos Básicos](../as21-aprendendo-python-conceitos-basicos.md) › [Dicionários e métodos](as21-m04-dicionarios-e-metodos.md)

← [Desafio – jogo dos estados](../m04-dicionarios-e-metodos/as21-m04-a08-desafio-jogo-dos-estados.md) · [Quiz – Dicionários e métodos](../m04-dicionarios-e-metodos/as21-m04-a10-quiz-dicionarios-e-metodos.md) →

Material: <https://drive.google.com/file/d/1oZwIEIHWJmmrgWn85AOYGhsd9M4pR-yp/view?usp=drive_link>

## Transcrição

**[00:00]** Fala galera, beleza? Eu vim aqui do futuro, estou num estúdio diferente, estou num lugar diferente, mas é porque a gente quer, na verdade, complementar um pouquinho o curso de Python básico com uma aula extra, onde a gente vai falar de um assunto específico, que é compreensão de lista. Então, a gente percebeu que fazia sentido passar esse conteúdo também no curso de Python básico, então, pra isso eu estou gravando essa aula, um pouquinho depois as outras, pra vocês não estranhem que é um setup um pouco diferente, mas, basicamente, vocês podem encarar isso com um conteúdo extra, simplesmente uma aula a mais, um conhecimento a mais, que eu vou passar aqui agora pra você. Então, eu acabei de falar nesse nome, compreensão de lista, mas o que é de fato uma compreensão de lista? Pra gente entender, eu quero primeiro construir um pequeno loop aqui em Python com vocês. Então, eu vou criar aqui uma lista de valores, eu vou usar aqui o list e a função range, passar aqui o valor 10 dentro, então teriam os números aqui de 0 a 9.

**[00:53]** E agora, eu vou criar uma outra lista aqui assim, que eu vou chamar de maiores que 5. Ela vai começar com uma lista vazia, e como vocês já viram ao longo das aulas, ao longo dos exercícios, a forma muito comum que a gente tem de pegar uma lista já existente, modificar ela, ou passar alguns valores pra dentro de outra lista, é usando um for loop. Então, vamos imaginar que assim eu tenho uma lista desses valores, e que eu quero que essa lista resultante tenha só os valores que são maiores que 5. Então, nesse caso aqui, eu vou fazer um for loop, e o que eu tenho que fazer aqui é checar pra cada um desses valores, se eles vão bater com essa condição de ser maior que 5, e caso sim, eu vou adicionar eles pra dentro dessa lista. Então, se o valor for maior que 5 aqui, eu vou pegar aquela lista de maiores que 5, usar o método append, passar o valor aqui pra dentro dessa lista.

**[01:40]** Então, basicamente é isso, eu vou filtrar essa lista de valores pelos valores que são maiores que 5. Então, basicamente é isso, eu vou filtrar essa lista de valores pelos valores que são maiores que 5, que vão aparecer dentro dessa lista aqui. Então, eu vou aqui embaixo printar a lista original de valores, e printar também essa lista agora de maiores que 5, pra gente ver a diferença. Vou executar aqui em cima, vejam aqui a lista de valores originais, indo de 0 a 9, e agora só os valores maiores que 5 nessa segunda lista. Então, essa é uma forma bastante padrão pra gente pegar uma lista e criar uma nova, filtrando alguns elementos daquela lista inicial. Mas existe uma forma da gente reestruturar esse bloco todo aqui em uma linha única, e isso é uma compreensão de lista. A compreensão de lista aqui funciona da seguinte forma, vou dar alguns entries aqui pra gente ver melhor, eu vou redefinir aqui a lista, maiores que 5, igual, e aqui dentro eu vou escrever uma expressão que vai ser equivalente a isso que tá acontecendo aqui em cima.

**[02:38]** Então, o que eu vou fazer aqui dentro é, cada um dos elementos dessa lista vai ser o valor, para cada valor nos valores, se o valor for maior do que 5. Então, essa é a forma de escrever, olha só. Eu tô definindo que a lista maiores que 5 vai ter um valor, pra cada um dos valores na lista de valores inicial, se o valor for maior que 5. Essa é a forma que vocês podem ler e vocês podem interpretar isso daqui assim. Então, é quase como se fosse aqui o resultado esperado, e aqui assim, pra cada um dos elementos de uma sequência que eu tô passando, e aqui uma condição pra que o resultado apareça dentro dessa lista. Ou de outra forma, se vocês quiserem olhar assim, é quase como se a gente tivesse pegado os elementos desse for loop e desmembrado aqui pra dentro da lista, olha só.

**[03:27]** for valor em valores é exatamente o que tá escrito aqui, mas sem os dois pontos, if valor maior que 5 é exatamente isso aqui que tá escrito, sem os dois pontos. E aí depois, como eu tô dando append do valor, é isso que eu tenho que passar nessa parte aqui. Aí eu vou executar de novo, vejam que essa maior que 5 aqui vai ser sobrescrita aqui embaixo, então, o que vai ser printado aqui assim é essa nova lista que eu tô criando aqui. E vejam que acontece a mesma coisa. Ou seja, esse código aqui que eu acabei de criar, que é a compreensão de lista, ou o código acima, vou comentar aqui e executar de novo, é exatamente a mesma coisa. Uma coisa que eu gosto de fazer aqui em compreensão de listas, eu acho que pra ficar um pouco mais claro cada um dos blocos e partes, pra não ficar também um código todo escrito pra direita, é quebrar e dar alguns enters aqui no meio, porque aí a gente consegue ver melhor cada uma das partes.

**[04:15]** Eu boto aqui o valor, eu boto aqui assim então o for loop, e depois embaixo a condicional, pra ficar uma estrutura mais ou menos nesse formato aqui. Porque aí fica um pouco mais claro aqui quem são os elementos que eu tô botando, qual é a sequência que eu tô iterando em cima pra criar cada um desses elementos, e qual é o tipo de filtro, o tipo de checagem que eu faço pra cada valor, pra considerar se ele entra ou não nessa lista. Então vocês poderiam pensar que isso daqui é quase como se fosse o resultado, isso daqui no meio é quase como se fosse um para cada elemento numa sequência, e aqui é quase como se fosse se condição. Dessa forma aqui. E efetivamente também o que a gente tem aqui em cima.

**[05:01]** Aqui seria o resultado, aqui seria para cada elemento na sequência, e aqui seria o se condição. E por último, eu quero mostrar que vocês não precisam necessariamente passar só um valor aqui, assim vocês poderiam fazer qualquer tipo de alteração nele. Então se eu pegar aqui, eu vou só mudar o nome dessa lista aqui pra resultado, porque agora não vai mais fazer sentido chamar ela de maiores que 5, mas o que eu vou fazer aqui sim é botar valor mais 10, por exemplo. Então ele vai passar por cada um daqueles valores, e pra cada valor que inicialmente era maior que 5, ele vai botar nessa lista nova valor mais 10 aqui sim. Então eu vou executar aqui, vejo que agora é aqueles mesmos valores anteriores, só que somado a 10. É equivalente, na verdade, nessa linha onde eu faço o append botar algo como isso, valor mais 10. Então eu tô, na verdade, mudando o valor que tá entrando nessa lista no final.

**[05:47]** Uma forma da gente criar uma nova lista, principalmente usada pra gerar uma lista a partir de outra, da forma como a gente fez aqui, e muitas vezes a gente bota ou uma condição pra só passar alguns elementos, então a gente serviria efetivamente como um filtro, ou então modificando cada um daqueles valores, no caso aqui sim eu somei valor mais 10, mas eu poderia estar passando pra dentro de uma outra função que pega o valor e faz alguma lógica, enfim, retorna um outro número, e a gente consegue fazer toda essa lógica, que geralmente a gente precisaria botar um for loop aí, pelo menos 4 linhas, resumidas em uma linha apenas. Claro que aqui eu dividi pra ficar mais claro, mas a gente poderia ter escrito toda ela numa linha só. Então é isso pra essa aula adicional, fiquem agora então com o conteúdo regular desse curso, abraços e até a próxima.

---

← [Desafio – jogo dos estados](../m04-dicionarios-e-metodos/as21-m04-a08-desafio-jogo-dos-estados.md) · [Quiz – Dicionários e métodos](../m04-dicionarios-e-metodos/as21-m04-a10-quiz-dicionarios-e-metodos.md) →
