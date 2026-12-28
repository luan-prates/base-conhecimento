---
tipo: aula
curso: "Analista de Dados"
disciplina: "Dashboards com Dash"
modulo: "Técnicas avançadas em callbacks"
aula: 5
titulo: "Detecção de triggers em callbacks"
duracao: "06:53"
status: transcrita
conteudo_id: 1846
video_id: "23a11d0b-0e7a-47e3-b88e-1e159efc3a41"
temas: []
---

# Detecção de triggers em callbacks

[Analista de Dados](../../00-analista-de-dados.md) › [Dashboards com Dash](../da29-dashboards-com-dash.md) › [Técnicas avançadas em callbacks](da29-m03-tecnicas-avancadas-em-callbacks.md)

← [Lidando com variáveis globais – Callbacks](../m03-tecnicas-avancadas-em-callbacks/da29-m03-a04-lidando-com-variaveis-globais-callbacks.md) · [Apresentação do projeto de vendas em supermercados](../m04-primeiro-projeto-dashboard-de-analise/da29-m04-a01-apresentacao-do-projeto-de-vendas-em-supermercados.md) →

Material: <https://drive.google.com/file/d/1H3sGGjNUM-ASXB7fCuibI9gUohxcEA54/view?usp=sharing>

## Transcrição

**[00:00]** Para a última aula desse módulo, eu quero ensinar a vocês a como detectar qual dos inputs trigou o callback. Vamos supor que vocês tenham algum dashboard como esse, que tenham três botões que estão linkados dentro do mesmo callback. É muito comum, às vezes, a gente querer, se o botão 1 foi clicado, eu quero fazer uma coisa, se o botão 2 foi clicado, eu quero fazer outra e assim por diante. Então, para isso, é importante nós detectarmos quem trigou. Ou seja, dentro do contexto do callback, qual foi o responsável por fazer a sua execução. Então, esse meu dashboard aqui é bem simples. Eu fiz aqui um layout contendo esses três botões, uma div aqui embaixo contendo container ctx-exemplo, para mostrar o contexto. Para a gente detectar quem fez esse trigger, eu vou vir aqui em cima do meu projeto e eu vou colocar o import do callback context.

**[00:49]** Ele que vai ser útil dentro do meu callback para detectar quem o fez. Então, para isso, eu vou fazer uso de uma bibliotequinha um pouquinho mais chata, que é o import pdb, que eu ensino no curso do Python Starter, que é muito boa, eu uso muito ela para debugar dentro de callbacks. Às vezes, é chato a gente conseguir replicar o que o Python está recebendo aqui no Jupyter dentro de um callback. Eu acho melhor quando a gente faz por fora. Então, aqui eu prefiro utilizar o pdb e a gente vai colocar o pdb.settrace e a gente vai congelar o nosso código na linha 20 para poder ir inteirando e vendo os valores que ele tem aqui embaixo. Então, eu vou reexecutar o meu projeto, vou voltar aqui e aqui reparem que o pdb já parou nessa linha, ele está dentro desse callback.

**[01:36]** Nesse caso, ninguém foi clicado, porque lembrem, o nosso callback, todos os callbacks são executados na primeira vez que a gente roda o projeto. Então, se eu tentar ver quanto vale o btn1, ele é none, tanto que não aparece nada aqui na variável. O btn2 também é none, o btn3 também é none. Ninguém clicou em nada aqui. Então, todo mundo é none, essa é a primeira execução, nada aconteceu. Eu vou dar um C, que o C para o pdb significa continue, ou seja, avança e deixa o projeto rodar. Vou ter que dar mais um C, agora sim. Ele parou aqui e está esperando alguma coisa acontecer. Vou voltar no meu projeto e vou clicar no botão 1, por exemplo. Ao clicar no botão 1 e voltar no projeto, a gente caiu de novo dentro, reparem que agora a gente tem o pdb marcado aqui dizendo que o projeto foi congelado.

**[02:24]** Se eu perguntar para o btn1, ele vai ter 1, porque lembrem, a variável aqui é nclicks, quantidade de clique do btn1. Então, ele é 1, foi a primeira vez que ele foi clicado. O btn2 segue sendo none e o btn3 segue sendo 3. Então, a primeira forma que nós poderíamos fazer é olhando a quantidade de cliques, guardando ali na variável. Ah, btn1 está assim, btn2 está de tal forma, se houve variação, a gente poderia detectar que houve no btn1. Só que isso aqui é muito difícil, não faz sentido a gente ficar guardando variáveis para detectar quem fez. E tem alguns componentes que é muito mais difícil de entender, não tão simples quanto um inteiro, como é o caso da quantidade de cliques. Eu vou dar um C aqui, vou vir aqui agora, vou clicar no btn2 e eu, ao colocar o btn1, reparem que ele agora não é mais none, ele veio como 1 e o btn2 agora também é 1.

**[03:13]** Então, essa estratégia por avaliação de quantidade de cliques não faz sentido, ela é muito difícil, por isso que a gente faz uso do callback context. O callback context é passado junto dentro do callback, ele vai nos dar algumas instruções sobre quem trigou esse cara. Então, aqui a gente tem um objeto um pouco confuso de entender, só que dentro dele a gente tem o trigger, ou seja, quem fez o trig, quem disparou a ação para fazer esse projeto rodar. E aqui, ao acessar o trigger, ele sempre nos passa uma lista, a gente repara que é uma lista por conta desse colchete aqui fora, e dentro dessa lista a gente tem um dicionário que tem algumas instruções aqui, muito poderosas para entender quem fez esse nosso callback.

**[03:58]** Nesse caso, ele nos passa o próprio ID, ou seja, o ID de quem fez essa execução. Nesse caso, ele nos diz que é o btn2ctxexemplo.nclicks, aqui a gente tem o ID, aqui eu tenho a propriedade. Então, reparem, eu cliquei no elemento 2, esse aqui é o ID do elemento 2 e essa aqui é a propriedade, por isso a gente tem o nclicks. E eu tenho aqui o valor também, que é justamente o que está sendo passado, que é o btn2. Então, para detectar quem fez esse trigger, eu poderia pegar o meu callback context, acessar aqui o ponto triggered, acessar o elemento 0, eu vou selecionar isso aqui e vou copiar para fazer uso depois. Aqui ele nos dá esse dicionário, eu poderia acessar dentro desse dicionário a chave propid, então eu vou colocar aqui um colchete, abrir uma aspas, colocar propid, fechar aspas, ele me retorna que deu erro, porque eu coloquei prod, é prop.

**[04:59]** Aqui ele me tem uma string, então se eu quisesse definir quem triggou quem aqui, bastaria simplesmente eu pegar essa string agora, eu vou dar um split, eu quero quebrar essa string nesse ponto, vou colocar o ponto aqui como sendo elemento de troca. Quando a gente usa um split numa string, o resultado é uma lista. Então agora eu tenho essa lista e eu vou colocar que eu quero o elemento 0. Então esse é o trecho de código que nós colocamos aqui para detectar qual o ID de quem triggou. E isso aqui eu vou retornar para encaixar na minha função, no meu output, aqui na minha DIV, para vocês verem em tempo real como isso aqui funciona. Então eu salvo o projeto agora, eu vou limpar ele, vou salvar de novo, vou vir aqui, vou atualizar o projeto, vou dar um C para ele poder se liberar, aliás, eu vou pausar e vou rodar de novo só para funcionar melhor.

**[05:56]** Então aqui na primeira execução nada acontece, ele não printa, agora se eu clico aqui, olha lá, ele está colocando quem que é o elemento que está triggando o meu callback. Então isso aqui seria útil se vocês quiserem, por exemplo, eu quero fazer quando, e se isso aqui for igual a, por exemplo, esse elemento, ou seja, esse ID aqui, eu quero fazer operação 1, por exemplo, eu quero fazer alguma coisa aqui, ou poderia fazer alguma coisa diferente quando esse cara tivesse sido executado. É assim que vocês fazem para detectar, ok? Qualquer dúvida que tenha ficado não só sobre essa aula, mas esse módulo um como um todo, deixe nos comentários. Ele, de novo, é um módulo mais útil para vocês entenderem ferramentas, mas nos projetos vai ficar claro como a gente faz uso de todos esses conceitos ao mesmo tempo, e acho que talvez vai abrir a mente de você quando virem os projetos rodando em tempo real.

**[06:48]** Forte abraço, espero que tenham gostado e compreendido, qualquer dúvida deixe nos comentários.

---

← [Lidando com variáveis globais – Callbacks](../m03-tecnicas-avancadas-em-callbacks/da29-m03-a04-lidando-com-variaveis-globais-callbacks.md) · [Apresentação do projeto de vendas em supermercados](../m04-primeiro-projeto-dashboard-de-analise/da29-m04-a01-apresentacao-do-projeto-de-vendas-em-supermercados.md) →
