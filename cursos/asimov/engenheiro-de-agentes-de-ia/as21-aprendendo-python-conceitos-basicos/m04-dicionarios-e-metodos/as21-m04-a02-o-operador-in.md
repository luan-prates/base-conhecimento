---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Aprendendo Python: Conceitos Básicos"
modulo: "Dicionários e métodos"
aula: 2
titulo: "O operador in"
duracao: "06:01"
status: transcrita
conteudo_id: 1332
video_id: "4bd6a54d-a0ec-4809-b896-fcc674c96682"
temas: []
---

# O operador in

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Aprendendo Python: Conceitos Básicos](../as21-aprendendo-python-conceitos-basicos.md) › [Dicionários e métodos](as21-m04-dicionarios-e-metodos.md)

← [Dicionários](../m04-dicionarios-e-metodos/as21-m04-a01-dicionarios.md) · [Métodos em Python](../m04-dicionarios-e-metodos/as21-m04-a03-metodos-em-python.md) →

Material: <https://drive.google.com/file/d/1oZwIEIHWJmmrgWn85AOYGhsd9M4pR-yp/view?usp=drive_link>

## Transcrição

**[00:00]** Nessa aula eu vou demonstrar para vocês o uso de um outro operador que a gente vai conseguir utilizar tanto com dicionários quanto com as outras sequências que a gente já trabalhou em algumas aulas anteriores. Esse operador é o IN. Ele serve para a gente checar se o valor está dentro de uma sequência, dentro de um dicionário, por exemplo. Para usar ele, eu vou abrir aqui de novo o console e eu vou definir de novo aquele mesmo dicionário aqui de capitais. E como é que ele funciona? Basicamente, eu só preciso passar um valor, por exemplo, Brasil, perguntar se está dentro do dicionário com IN, a palavra significa dentro em inglês, e aí eu botar capitais. E aí ele vai me retornar, sim, Brasil, a palavra Brasil está dentro do dicionário capitais. No caso, dentro do dicionário aqui significa que ele é uma chave. Então eu vou perguntar todas as chaves.

**[00:45]** Se eu procurar por um valor, ele vai retornar que é falso. Eu posso demonstrar isso para vocês aqui procurando, por exemplo, por Brasília. Lembrando de passar também o acento aqui. Ele vai retornar que é falso porque Brasília não é uma chave do dicionário. Se eu tivesse Brasília como uma das chaves, ele me retornaria TRUE. Claro que nesse dicionário não faria sentido, mas do ponto de vista da programação, ele retornaria TRUE. E como vocês podem imaginar, se eu passar aqui um outro país, por exemplo, Inglaterra, se não estiver lá dentro, ele vai retornar também que não é verdadeiro. A palavra Inglaterra não é uma das chaves do dicionário. E seguindo essa lógica, eu consigo evitar o problema que a gente teve antes, que é quando eu acesso uma chave que não existe no dicionário. Poderia fazer uma coisa desse tipo aqui. Vou botar aqui o dicionário das capitais. Vou botar aqui assim que o país que eu estou procurando pode ser Inglaterra.

**[01:33]** E aí eu vou botar um código aqui embaixo do tipo se o país estiver dentro do dicionário de capitais, ou seja, se ele for uma chave, eu vou printar FSTRING a capital de... Aí o nome do país é... E aí o nome da capital. E se isso não for verdade, o else, então eu vou printar não há capital registrada para o país, país, e aí passar aqui dentro dele a variável. Vamos executar isso. Você vê que ele vai mostrar que não tem capital registrada para o país Inglaterra, que é exatamente o que aconteceu. Eu não tenho aquele valor aqui dentro. Estou perguntando se a Inglaterra está dentro das chaves desse dicionário.

**[02:21]** No momento que eu chegar aqui e trocar para Brasil, por exemplo, e rodar de novo, aí vocês vão ver que eu fiz um erro aqui. Eu falei que é capital, mas eu não peguei essa variável aqui. No caso, tem que ter uma linha antes, onde eu defino essa capital, que vai ser justamente o dicionário de capitais passando a chave do país. Então ficou faltando essa linha aqui. Mas vocês veem que aparece aqui embaixo a capital de Brasil, é Brasília. E claro, como a gente está falando aqui de FSTRING, eu poderia também pegar simplesmente esse capitais, esse capitais aqui assim com essa chave colchete país, e passar aqui para dentro diretamente. Ele vai funcionar dessa forma também, caso vocês prefiram. Como eu comentei antes, esse operador IN, ele não serve somente para dicionários, mas ele serve para qualquer uma das sequências que a gente já trabalhou antes. Então vou exemplificar isso aqui para vocês.

**[03:06]** Vou abrir de novo aqui o nosso console. Vamos criar aqui assim, por exemplo, uma lista de valores. Uma lista com 1, 2, 3. Eu posso perguntar se o 4 está dentro da lista de valores, vai dizer que é falso. Perguntar se o 3 está dentro da lista de valores, vai dizer que é verdadeiro, e assim por diante. Da mesma forma, você pode imaginar que eu posso perguntar se isso for uma tupla, vai ser a mesma coisa, não vai ter nenhum mistério, posso fazer os mesmos testes de antes, que vai acontecer da mesma forma. No caso de strings, tem um ponto interessante. Vou criar aqui um texto, por exemplo, Eu estou estudando Python na Asimov Academy. Criei esse texto aqui, e eu posso perguntar se, por exemplo, a palavra Python está dentro do texto, e ele vai retornar TRUE.

**[03:53]** Então no caso de um string, eu posso perguntar não só um caractere específico, que também funciona, vou perguntar aqui se existe o caractere O dentro desse texto, ele retorna TRUE. Mas eu posso também perguntar palavras inteiras, ou até pedaços inteiros de frase, por exemplo. Aqui, estou estudando, está dentro desse texto, tá sim. Lembrando que em strings, letras maiúsculas e letras minúsculas são coisas diferentes, se eu botar um O maiúsculo aqui no final desse estudando, ele vai retornar que é falso, porque não existe esse string, ou esse substring aqui assim, dentro desse texto aqui em cima. E se vocês lembrarem, lá da aula de While True, onde eu mostrei para vocês como vocês podem criar aquele loop infinito que fica pedindo para o usuário o input correto, vocês podem agora melhorar um pouquinho aquele loop, vou mostrar aqui para vocês, fechar essa janela, fechar essa parte aqui, copiar aqui o código que eu tenho daquela aula, então esse aqui era o código daquela aula, eu tenho aqui o loop While True, ele vai sempre pedir o input do usuário, se a pessoa apertar Q, vai dar um break, vai sair fora, porque é a opção para sair, que a gente definiu aqui atrás, e aqui é o ponto importante, se a opção for diferente de 1 e a opção diferente de 2.

**[05:01]** Agora que a gente conhece o WHIN, a gente pode simplificar isso, por exemplo, se a opção NÃO, a palavra NOTA aqui, estiver dentro de uma tupla com esses dois elementos aqui, lembrar de botar a vírgula aqui, mas então ficou basicamente isso, se a opção NÃO estiver dentro dessa tupla, aí faça essa opção aqui, dizendo que a opção está inválida, dite 1 ou 2 e continue. Vamos ver isso executando, se eu botar 1, ele vai dar que a opção selecionada é 1, se eu botar 2, vai dar que é 2, e se eu botar qualquer outra coisa, ele vem para esse caso da opção inválida. Então aqui é a forma que a gente tem para simplificar um pouco essa lista de opções, eu poderia ter mais opções aqui, 1, 2, 3, e assim por diante, o quanto eu quiser de botar de opções aqui dentro, mais fácil do que ter que ficar botando aquele se a opção é diferente disso, se a opção é diferente daquilo, e assim por diante.

**[05:50]** Essa é uma forma de reduzir essa checagem. Então visto agora a ideia de dicionários e do operador WHIN, a gente vai passar para um outro conceito muito importante dentro de Python, que são os métodos. Até a próxima aula.

---

← [Dicionários](../m04-dicionarios-e-metodos/as21-m04-a01-dicionarios.md) · [Métodos em Python](../m04-dicionarios-e-metodos/as21-m04-a03-metodos-em-python.md) →
