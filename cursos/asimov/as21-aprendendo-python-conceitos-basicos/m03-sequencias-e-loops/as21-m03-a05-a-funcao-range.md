---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Aprendendo Python: Conceitos Básicos"
modulo: "Sequências e loops"
aula: 5
titulo: "A função range"
duracao: "05:29"
status: transcrita
conteudo_id: 1312
video_id: "da277445-3b57-404a-8475-c73ddd30a675"
temas: []
---

# A função range

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Aprendendo Python: Conceitos Básicos](../as21-aprendendo-python-conceitos-basicos.md) › [Sequências e loops](as21-m03-sequencias-e-loops.md)

← [Slicing](../m03-sequencias-e-loops/as21-m03-a04-slicing.md) · [For loops](../m03-sequencias-e-loops/as21-m03-a06-for-loops.md) →

Material: <https://drive.google.com/file/d/1oZwIEIHWJmmrgWn85AOYGhsd9M4pR-yp/view?usp=drive_link>

## Transcrição

**[00:00]** Então, nessa aula, eu quero mostrar para vocês a função range, que vai ser muito útil para as próximas aulas, quando a gente for falar de alguns loops. O que a função range faz? A função range aceita um valor, por exemplo 10, e ela vai gerar uma sequência de números em memória que vai até aquele valor. Aqui eu vou dar enter, só para vocês verem que ele não vai mostrar os valores ainda. Então, para exibir os valores, eu tenho que passar, por exemplo, para dentro de uma lista. E agora vocês vão ver que ele gerou de fato aqueles valores indo de 0 até 10. Por que o range funciona dessa forma? Ele funciona assim porque é como se fosse um carro já no ponto de largada de uma corrida, mas que ainda não acelerou. Então, ele está pronto para gerar aqueles números, mas ele só vai gerar de fato na hora que eu pedir para ele gerar, por exemplo, passando para dentro de uma lista. E possivelmente, vocês já notaram, que apesar de eu passar o range 10 aqui assim, ele não incluiu o valor 10 aqui no final da lista gerada aqui nesse exemplo.

**[00:51]** Isso aqui é muito parecido com o que a gente acabou de ver na aula de slicing, e na realidade o range e o slicing funcionam com uma sitaxe muito parecida de início, fim e pulo. Então, por exemplo, eu vou gerar aqui uma sequência números em memória, vou só botar aqui, preencher com todos os números, até 10, vou botar aqui de 0 a 10. E eu vou usar esse exemplo aqui para comparar um pouquinho o range com o slicing que a gente acabou de ver. Então, por exemplo, se eu quisesse pegar do elemento de índice 1 até o índice 5, eu faria com o slicing dessa forma aqui, 1, 2, 5. Aqui eu fiz dessa forma o exemplo justamente para que o índice 1 bata com o número 1, para ficar um pouquinho mais fácil da gente entender. Mas vocês vão ver que assim ele vai retornar os números 1, 2, 3, 4.

**[01:37]** Então, vem aqui do índice 1, lembrando que aqui seria o índice 0, índice 1, 2, 3, 4, até o índice 5, mas sem incluir aquele elemento, pegou esses caras aqui no meio, 1, 2, 3, 4. Da mesma forma, a gente poderia ter chegado nessa mesma sequência usando o range da seguinte forma. List, para transformar em list, do range que vai de 1, 5. Então, olhem que já eram os mesmos números e eu estou, basicamente, esses mesmos números que eu passei aqui no slicing, estou passando aqui dentro no range. Isso vai ser verdade para todos os tipos de sequência de números que a gente pode querer criar. Então, de novo, mais um exemplo, números indo de 0, ou seja, do primeiro elemento, até 10, que seria o último elemento aqui, mas eu não vou incluir ele, porque lembrem que o último elemento nunca é incluído, o final, e vou ir de 2 em 2.

**[02:26]** Então, eu vou pegar, basicamente, todos os números pares aqui, foi aqui assim do 0, foi pulando, sem chegar no 10, sempre pulando de 2 em 2. Da mesma forma, list range indo de 0, 10, 2, 0, 10, 2, vai gerar na mesma sequência aqui no final. É claro que os dois não são completamente equivalentes, o slicing eu estou fazendo isso para dividir uma sequência qualquer, poderia ser uma sequência de strings, poderia ser um string só que eu estou pegando os caracteres, como a gente viu nos outros exemplos, e o range realmente utilizado para gerar uma sequência de números. Então, estou falando aqui de números seguindo uma certa lógica ali na sequência, mas efetivamente, essa ideia de início, final e pulo, ela funciona tanto para o slicing quanto para o range, e vocês devem ter percebido também que ao longo do tempo eu fui passando argumentos, ou número de argumentos diferentes aqui para o range.

**[03:19]** Então, ele aceita, na verdade, de três formas, se eu botar um elemento só, range 10, por exemplo, vou transformar isso em lista na verdade para a gente conseguir ver os números, mas se eu passar um elemento só, ele interpreta isso como valor final, e ele vai de 0, andando de 1 em 1, até o valor final, lembrando que o final nunca é incluso em Python. Se eu passar dois valores, se eu botar aqui, por exemplo, range 5, 10, então ele interpreta esse como sendo o inicial e esse como sendo o final, e ele vai então de 5 a 10 e inclui o 10. E para o final, posso ter aquele valor do pulo, então se eu passar um terceiro valor, ele vai interpretar nessa ordem, que é o início 5, final 10, e o pulo menos 1, por exemplo. Ah, nesse caso acho que não vai funcionar. Vou botar o pulo 2, então. Aqui ele vai pegar cada um dos elementos pulando de 2 em 2, porque ele interpreta o último como sendo o pulo.

**[04:06]** Então é a mesma ideia, realmente, do slicing de início, fim e pulo. E vocês devem estar imaginando, o range a gente vai conseguir usar para gerar uma lista de números muito grande, de uma forma bastante simplificada, e de acordo com uma certa lógica. Por exemplo, quero gerar todos os números indo de 1 a 1.000. Poderia fazer list, range, 1, começando no 1, até o 1.000 e 1.000. Então detalhe aqui, se eu botar 1.000, ele vai ir até o 999 e não vai incluir o 1.000, então depende se eu quero o último elemento ou não, mas na hora que eu der enter aqui, vocês vão ver que ele vai rodar, acho que nem vai caber tudo no output aqui, o output começa, ele tem um certo limite de linhas que ele mostra aqui, para não ficar uma coisa muito grande, então ele já está aqui no 500, na parte mais de cima, mas vocês vejam que ele conseguiu botar todos os números até 1.000, ele gerou uma lista com 1.000 números dentro, ordenados.

**[04:54]** Ou se eu quisesse, por exemplo, pegar os números, sei lá, pares, indo de 0 até 300. Então poderia partir aqui assim de 0, e eu vou pegar aqui até 301, para incluir o valor 300, que é uma coisa que eu quero nesse caso, e pulando de 2 em 2. Aí de novo, ele gerou essa lista para ir muito facilmente, vamos ver se a gente chega até o começo dela, dá para ver aqui assim, com esses elementos dessa lista. Então realmente é uma função que é muito útil para a gente gerar esses tipos de sequências numéricas, e também vai ser útil quando a gente for falar de loops na próxima aula. Então até lá.

---

← [Slicing](../m03-sequencias-e-loops/as21-m03-a04-slicing.md) · [For loops](../m03-sequencias-e-loops/as21-m03-a06-for-loops.md) →
