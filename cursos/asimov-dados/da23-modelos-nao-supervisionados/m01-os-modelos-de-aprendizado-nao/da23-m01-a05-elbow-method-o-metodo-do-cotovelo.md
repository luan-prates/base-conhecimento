---
tipo: aula
curso: "Analista de Dados"
disciplina: "Modelos Não Supervisionados"
modulo: "Os modelos de aprendizado não supervisionado"
aula: 5
titulo: "Elbow Method (O método do cotovelo)"
duracao: "05:07"
status: transcrita
conteudo_id: 1989
video_id: "26a27e94-de41-46a6-8873-d539b1472a80"
temas: []
---

# Elbow Method (O método do cotovelo)

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos Não Supervisionados](../da23-modelos-nao-supervisionados.md) › [Os modelos de aprendizado não supervisionado](da23-m01-os-modelos-de-aprendizado-nao.md)

← [Problemas do K-Means](../m01-os-modelos-de-aprendizado-nao/da23-m01-a04-problemas-do-k-means.md) · [Mixture Models](../m01-os-modelos-de-aprendizado-nao/da23-m01-a06-mixture-models.md) →

Material: <https://drive.google.com/file/d/1WqC2DVJD1ZEkNE5sDrOrXLQtgDuGKkjF/view?usp=sharing>

## Transcrição

**[00:00]** E a última grande questão no mundo do K-Means é como é que a gente faz para encontrar um valor de K ideal? Porque nos dados que a gente veio trabalhando até então, era muito fácil a gente simplesmente olhar para o conjunto e ver que aqui provavelmente devem ter 3 clusters, aqui devem ter 5, aqui devem ter 4. Porque a gente tinha um conjunto de dados bem simples, com duas dimensões. Só que na vida real isso não vai acontecer, a gente vai ter centenas, milhares às vezes, de dimensões e não vai ser possível fazer uma inspeção visual. Então, para isso desenvolveu uma técnica matemática, onde a gente vai tentar encontrar o valor de K que me dê a melhor relação entre K e um termo que eu vou discutir com vocês chamado inércia. O que é inércia? Vamos pegar o nosso conjunto de dados anterior aqui, vamos analisar os clusters que a gente formou. A gente tem aqui 4 clusters. A inércia de cada um dos clusters vai ser o somatório quadrado de todas as distâncias dos pontos até o cluster.

**[00:51]** Se a gente criasse um gráfico para isso, por exemplo, eu poderia plotar aqui a inércia, aqui no eixo Y, e eu poderia plotar o N, que seria o valor do K que eu estou testando. Então, se eu coloco o N igual a 1, ou seja, um cluster para esses problemas, talvez não seja uma boa representação. Poderia substituir aqui por esse cluster central, nesse ponto aqui, todos esses 4. Teriam pontos muito distantes aqui dele, e o nosso valor de inércia ele seria aqui no alto. Se eu crio, por exemplo, 2, talvez eu consiga uma redução da inércia. Vai chegar um ponto de K ótimo, onde eu vou ter o que a gente chama de um cotovelo, entre aspas. É basicamente isso. É um ponto ideal para o nosso conjunto de dados, onde a gente para de ter ganhos expressivos de queda de inércia.

**[01:40]** Reparem que nesse ponto aqui a gente tem uma certa inflexão nos dados. Esse é um ponto onde, se eu avançar muito além dali, eu não vou ter reduções expressivas no meu K, e é um ponto que a gente vai considerar como um ponto ótimo. Então, é este ponto de inflexão que a gente vai buscar no nosso método do cotovelo. Então, essa técnica leva o nome de Elbow Method, e eu vou implementar com vocês ela agora para um outro conjunto de dados. Então, eu copiei aqui uma outra função de MakeBlobs, que a gente já utilizou anteriormente, e criei alguns conjuntos de dados. E agora, eu vou pegar esse meu conjunto de dados, vou fitar um modelo, da mesma forma como eu fiz anteriormente. E esse nosso modelo, se eu pegar o meu K-means, eu posso acessar aqui o que a gente chama de inércia.

**[02:26]** Ou seja, seria o somatório quadrado de todas as distâncias dos pontos até os seus centroides. A gente tem um valor aqui de 993. Esse valor não representa muita coisa, tá? Ele é um valor sem dimensão, mas que vai ser útil para a gente conseguir se orientar nele para encontrar o melhor valor de K. Então, como é que eu poderia fazer isso? Eu poderia usar o mesmo conjunto de dados e treinar vários modelos com K diferente, e visualizar como isso se comporta, e procurar aquele ponto de que eu não tenho mais redução na minha inércia expressiva. Então, vamos lá. E eu vou criar uma figure com fig size igual a 25 por 6, só para a gente ter um tamanho relativamente grande. E o que eu faço? Eu vou iterar no intervalo de alguns valores de K que eu vou testar. Vamos supor aqui que eu teste 2, 3, 4, 5, 6.

**[03:13]** Para cada um desses valores, eu vou treinar um modelo novo, da mesma forma como eu tinha aqui, só que eu vou substituir o número de clusters por esse K que eu estou iterando. E, nesse meu gráfico, eu vou plotar esses valores. Só que antes de plotar, eu vou salvar duas variáveis que vão ser úteis para mim. Primeiro, eu vou chamar de listInertia, e o segundo eu vou chamar de listK. O que eu faço? Uma vez treinado o modelo, eu venho aqui, vou dar um listInertia, vou adicionar esse elemento que eu acabei de calcular aqui, ou seja, a inércia desse meu modelo recém-treinado, colocar nesse elemento de lista, vou pegar o meu listK aqui, e fazer a mesma coisa com o valor de K que eu acabei de treinar. Se eu executar esse modelo, aqui no caso eu criei uma figura, mas não o plotei ainda, só vou mostrar para vocês os resultados, então eu tenho aqui algumas inércias, e eu tenho aqui alguns valores de K.

**[04:06]** Se eu venho aqui no fim do meu gráfico, eu posso plotar isso, então vamos colocar aqui a x.plot, e eu vou plotar. O x vai ser o meu K, e o y vai ser a minha inércia. Ao visualizar isso para o conjunto de dados, reparem que eu tenho aqui um ponto, que seria, na minha opinião, este 4, onde eu tenho a menor redução do ponto anterior até ele, onde seria o meu ponto ótimo. Então, esse aqui seria um K ideal para esse meu problema. Essa técnica aqui é uma técnica bem simples, muitas vezes a gente pode fazer matematicamente essa representação também, mas visualmente a gente consegue ter uma boa ideia de um valor de K. Então é isso, espero que tenha ficado claro a essência do modelo de Keynins, ele é muito usado para fazer clasterizações em múltiplas dimensões, o conceito dele é bem simples, ele é uma das técnicas mais interessantes e úteis, eu acho, no mundo do aprendizado supervisionado, por conta disso, desses dois elementos.

**[04:59]** Qualquer dúvida que tenha ficado em relação a ele, deixe nos comentários abaixo, ou pergunte nos fóruns, e até a próxima aula.

---

← [Problemas do K-Means](../m01-os-modelos-de-aprendizado-nao/da23-m01-a04-problemas-do-k-means.md) · [Mixture Models](../m01-os-modelos-de-aprendizado-nao/da23-m01-a06-mixture-models.md) →
