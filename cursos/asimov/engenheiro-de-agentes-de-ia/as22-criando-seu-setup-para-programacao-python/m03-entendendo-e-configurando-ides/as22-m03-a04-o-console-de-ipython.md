---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Criando seu Setup para Programação Python"
modulo: "Entendendo e configurando IDEs"
aula: 4
titulo: "O console de iPython"
duracao: "05:23"
status: transcrita
conteudo_id: 1015
video_id: "e0e8e7fc-0536-4a33-ac1a-8b9280f27c53"
temas: []
---

# O console de iPython

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Criando seu Setup para Programação Python](../as22-criando-seu-setup-para-programacao-python.md) › [Entendendo e configurando IDEs](as22-m03-entendendo-e-configurando-ides.md)

← [Instalando e configurando o Pycharm](../m03-entendendo-e-configurando-ides/as22-m03-a03-instalando-e-configurando-o-pycharm.md) · [Jupyter Notebook e Jupyter Lab](../m03-entendendo-e-configurando-ides/as22-m03-a05-jupyter-notebook-e-jupyter-lab.md) →

Material: <https://drive.google.com/file/d/150By-AOXCjjxADwz7vYTFq3OQxC7JBNc/view?usp=sharing>

## Transcrição

**[00:00]** Bom galera, nessa aula aqui eu quero falar pra vocês do IPython, que é um interpretador de Python um pouquinho melhorado com alguns features que são melhores para se utilizar no dia a dia. Então quando a gente entra aqui no interpretador de Python padrão, digitando apenas Python, a gente consegue executar alguns comandos. Eu consigo criar aqui, assim, S igual a texto, S mais uns pontos de exclamação, só fazer uma soma aqui de números. Eu consigo fazer isso, consigo executar esse código, mas não fica muito claro o que está acontecendo, porque é tudo código branco, que assim essas linhas estão um pouco pressionadas uma em cima da outra e fica um pouquinho difícil de entender. O que existe para facilitar a nossa vida e o que foi desenvolvido ao longo do tempo com as pessoas que queriam ter um pouco mais de interatividade e um console de Python um pouquinho melhor, foi desenvolver o chamado IPython, que é Python Interativo, por isso o I no nome.

**[00:52]** Para instalar, a gente consegue com pip install ipython, dessa forma aqui, Python com I na frente. Então aqui eu terminei a instalação dele, agora se eu digitar IPython, a gente entra nesse terminal aqui do IPython. Então ele está mostrando aqui que é o Python, a mesma versão que a gente acabou de instalar. Então a gente usa o pip install para instalar dentro de uma versão de Python que já existe, por isso que está usando também a 3.12. E aqui eu posso usar aqueles mesmos comandos de Python, se eu botar, por exemplo, print olá mundo, aí vocês vejam que já está ficando um pouquinho mais claro. Ele já, por exemplo, marca onde começa e onde termina um parênteses, bota uma função aqui em verde escuro, bota esse tipo de dado aqui string em amarelo, já começa a ficar um pouco mais claro o que está acontecendo. As linhas são com esse in, aqui assim que fica também um pouco mais claro, x igual a 2, x mais 3, aí ele mostra que esses 5 aqui na verdade é o output dessa linha.

**[01:47]** Então é um pouco mais fácil da gente utilizar. No momento que a gente digita uma linha, se eu digitar agora aqui x de novo, vocês vejam que aparece aqui o mais 3, porque ele guardou que da última vez eu digitei dessa forma. Então se eu apertar agora ctrl e, ele já vai completar para mim. Isso é bastante útil em algumas linhas que são comuns de se usar, por exemplo, import pandas spd. Eu vou executar, ok, importei a biblioteca. Mas vamos dizer que eu estou rodando em algum outro momento, no futuro, em outra parte do código, eu vou voltar para isso. Se eu botasse agora in, ele já vai completar aqui para mim, eu dou ctrl e, e eu já vou conseguir executar a mesma linha de novo. Além disso, o ipy não permite algumas facilidades, por exemplo, eu posso usar o comando ls para listar os arquivos. Então mesmo que eu esteja agora em Windows, ele usa o ls para padronizar, de certa forma, então ele está listando os arquivos como se fosse o comando dir do Windows.

**[02:37]** Mesmo estando dentro do Python, eu consigo executar isso, então essa é a parte interessante. Posso até mudar de pasta, então se eu der desktop, por exemplo, e ele mudou aqui para o desktop. Se eu der agora ls, eu vou ver os arquivos que estão no desktop, meu script, novo script, é o que está aparecendo aqui do lado. Ele não aceita todos os comandos de cmd, mas alguns principais ele aceita dessa forma para que seja mais prático, para que a gente consiga, por exemplo, acessar uma outra pasta a partir desse interpretador de Python. Além disso, ele aceita o que se chama de comandos mágicos, por exemplo, se eu botar aqui %timeit, isso é um comando mágico, eles são iniciados sempre com % em IPython, e eu posso botar aqui algum código x mais 2, e ele vai agora rodar esse código diversas vezes e vai avaliar quanto tempo que demora para executar.

**[03:22]** Então aqui ele botou, demorou 48.3 nanosegundos para executar x mais 2, então por mais que a gente ache que seja um código que executa instantaneamente, isso não é verdade, o computador leva algum tempo para executar. E até dá aqui uma ideia de desvio padrão, que deu 1.47, então às vezes vai um pouquinho mais, às vezes um pouquinho menos, mas ele consegue medir um código para a gente que a gente quer executar. Se a gente tiver algum código específico ou diversos códigos que a gente quer comparar, essa é uma forma da gente comparar e ver qual que executa de forma mais rápida. Então só deixando claro aqui que isso aqui não é um comando de Python, isso aqui são esses comandos mágicos que só funcionam dentro de um console de IPython como esse. Outro comando que é interessante desses comandos mágicos é o run, então aqui por exemplo tem esse novo script, vou abrir aqui só para lembrar o que ele tem aqui dentro, mas ele tem por exemplo a variável x igual a 1, e o que eu posso fazer aqui assim pelo console de IPython é botar %run e botar o script que eu quero executar, novo script script.paste, ele vai rodar, ele printou até, ele executou aqueles prints, e o mais interessante é que as variáveis que estão dentro daquele script agora estão dentro do IPython aqui, se eu botar x, o x está valendo 1, porque era isso que era o valor dele aqui dentro desse novo script.

**[04:36]** E por fim um outro ponto que é interessante é que se eu tiver instalado o IPython dentro do meu ambiente de Python, então aqui eu estou no PyCharm e vejam que eu estou no 3.12 que foi onde eu instalei o IPython, se eu acessar o console de Python isso daqui assim já é um console de IPython na verdade, então agora eu posso usar aquela mesa mágica %run e passar o nome do arquivo aqui de cima que é main.py, vou executar, vejo que ele executou e ele até carregou as variáveis, ele deixa aqui do lado o x, é um inteiro, um int que vale 1. Então as IDEs geralmente já tem uma integração com o IPython desde que vocês tenham ele instalado no ambiente de Python de vocês, e ele é tão útil de fato que na verdade ele serviu como base para desenvolverem os notebooks de Jupyter, que é o tema que a gente vai falar na próxima aula.

**[05:21]** Até lá!

---

← [Instalando e configurando o Pycharm](../m03-entendendo-e-configurando-ides/as22-m03-a03-instalando-e-configurando-o-pycharm.md) · [Jupyter Notebook e Jupyter Lab](../m03-entendendo-e-configurando-ides/as22-m03-a05-jupyter-notebook-e-jupyter-lab.md) →
