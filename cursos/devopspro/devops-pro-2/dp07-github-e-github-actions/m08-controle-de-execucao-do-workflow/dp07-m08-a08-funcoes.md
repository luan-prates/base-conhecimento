---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Controle de Execução do Workflow"
aula: 8
titulo: "Funções"
duracao: "10:08"
status: transcrita
conteudo_id: 918
video_id: "1c3e8913-963c-43d9-a0ce-5e9d13913ad9"
temas: []
---

# Funções

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Controle de Execução do Workflow](dp07-m08-controle-de-execucao-do-workflow.md)

← [Expressões e Operadores](../m08-controle-de-execucao-do-workflow/dp07-m08-a07-expressoes-e-operadores.md) · [Controle de Execução](../m08-controle-de-execucao-do-workflow/dp07-m08-a09-controle-de-execucao.md) →

## Conteúdo

Lista de Funções

https://docs.github.com/en/actions/learn-github-actions/expressions#functions

## Transcrição

**[00:00]** Mas antes da gente começar a mexer com as operações de decisão, controle de fluxo, eu quero te mostrar aqui um outro recurso que o GitHub Actions tem, que são as funções. As funções nada mais são do que recursos que você pode utilizar para manipular ou exibir diferente as informações que são imputadas ou dos contextos também e dos parâmetros que você vai trabalhar no GitHub Actions de novo eu tenho aqui também um link com as principais funções utilizadas no GitHub Actions deixa eu abrir aqui ó eu tenho a listagem de funções e aqui embaixo a lista é bem grande aqui ó eu tenho aqui o contém eu tenho o start with eu tenho um end if eu tenho o formato então você vê que você pode fazer aqui diversas operações para te ajudar a trabalhar com os dados e trabalhar aqui com o controle de fluxo do seu do seu workflow inclusive a gente tem aqui né o twoJSON que foi o que eu já utilizei aqui algumas vezes para visualizar o formato ali visualizar as informações dos meus contextos então o twoJSON ele nada mais é do que uma função do GitHub Actions que pega os dados de um contexto e formata ele no formato JSON.

**[01:27]** Eu tenho também como fazer o processo inverso. Ele vai retornar um objeto JSON baseado numa string formatada em JSON. Como eu disse, cara, aqui a lista é bem grande de funções que eu posso utilizar. E eu quero mostrar para você aqui também alguns exemplos eu vou utilizar aqui os mesmos inputs de dados mas eu vou mudar aqui um pouquinho o que a gente vai fazer primeiro a primeira função que eu quero te mostrar é a função contém esse carinha aqui vamos lá aqui contém o que que o contém ele vai fazer ele vai verificar se o input a string que eu quero buscar ela contém dentro de um determinado texto então por exemplo eu vou fazer aqui a mesma coisa que eu fiz antes com o operador igual, mas agora eu vou utilizar o content.

**[02:25]** Então vamos lá, vou botar aqui função content, certo? E aqui eu vou executar o run, que vai imprimir aqui, echo, pegando aqui a minha expressão. pegando aqui a minha expressão, eu sempre vou utilizar uma expressão para poder acessar os dados e também fazer essas transformações na função, utilizar operadores, sempre vou utilizar aqui uma expressão para isso. E aqui no caso eu vou utilizar, ele já até completa aqui para mim o contém e eu vou verificar aqui se no meu input certo aqui no meu input ponto valor string eu tenho o meu ator eu tenho o nome lá do ator que o fsv-traço-aula. Então esse aqui é uma função a gente vai ver executando daqui a pouquinho então agora também vou utilizar uma outra função que vai ser a função format, que vai fazer formatação dos meus dados.

**[03:48]** Vamos ver aqui na documentação. Vamos ver aqui, ó, format. Eu recebo um formato de string, onde eu passo aqui, ó, os índices dos valores que eu vou passar depois e eu passo aqui os valores e ele vai format o meu o meu texto baseado nesse padrão então por exemplo eu posso vir aqui e botar no format para ele retornar aqui né um botar aqui um eco e aqui vou botar a expressão novamente e eu vou utilizar a função format pra colocar aqui que bota aqui os formatos que os inputs aqui botar quais são os formatos que a gente está utilizando então vou botar aqui ó formato string e aí eu boto aqui dois pontos, para dizer qual que eu estou utilizando como string.

**[04:49]** E aí eu passo aqui dessa forma. Agora eu vou passar aqui o formato number, certo? E aí coloco aqui o índiceice também vou botar aqui no caso um certo aqui eu botei aspas duplos no caso é aspas simples faz certo que dá certo isso que ele tá reclamando aqui então porque aqui é como se eu tivesse abrindo e fechando duas vezes então ele interpreta isso aqui como uma string única então aqui ó, vou botar aqui formato number certo? vou colocar aqui como formato boolean e aí coloco aqui dois pontos aqui no caso no caso não é zero é dois e aí dessa forma e aí aqui eu vou passar os valores e aí novamente eu vou botar na aqui os meus inputs como eu já estou dentro de uma expressão eu venho inputs.valorString, valorString, virgula inputs.valorNumérico, virgula inputs.valorBoolean, certo?

**[06:24]** E aí ele já interpreta aqui. Eu acho que eu fiz besteira. Está aqui. Fiz besteira. Tenho que fechar o parênteses aqui. Deixa eu conferir. Deixa eu ver aqui o que aconteceu. O que está dando de ruim aqui. O eco aqui não está funcionando. Por que? Deixa eu ver aqui o que houve. Ah! O eco aqui não está funcionando Por que? Deixa eu ver aqui o que houve Ah Já sei Fiz aqui errado Sim, faz certo, dá certo Tem que botar o comando eco aqui junto E aí, dessa forma Ele vai funcionar Beleza? Aqui é o format Agora, para mostrar por último a gente vai ver de novo aqui a minha função de ison bota aqui um som de zon nada mais faz do que pegar um objeto e transformar ele em json que no caso aqui a gente vai fazer o que eu já tinha feito antes que vai ser pegar aqui um contexto, pegar aqui no caso o GitHub e transformar ele para JSON.

**[07:35]** Pego aqui, pegar aqui o contexto GitHub. E aí a gente vai conseguir ver aqui alguns recursos de funções. Vou pegar aqui, adiciono e boto aqui funções. Beleza? Commit. Ok. Agora eu venho aqui e executo. Workflow Dispatch. Beleza? Vou executar aqui dessa forma mesmo vamos ver aqui que vai acontecer vamos ver agora aqui ó e já mostra aqui para mim e vamos ver aqui o resultado agora vamos ver aqui, ó função contente ele retorna falso, porque eu não coloquei o fsv aula ele vai retornar aqui, ó a formatação bonitinho, ó, formato string valor xpto o formato number ele vai botar aqui 20, formato boolean, ele botou aqui como tudo, na verdade poderia ser um input na input string input number e por aí vai mas a ideia aqui dá para pegar dessa forma pegar aqui ó função JSON e vai lá e mostra para mim se eu executar de novo aqui agora só que passando o nome aqui pegar aqui o evento foi parar aqui manualmente só que agora foi o seguinte eu vou botar fsv aula aula xp to dessa forma que fsv

**[09:19]** aulas pt o e aqui 20 beleza vamos executar ele vai ter que funcionar porque porque agora eu tô utilizando a função contém ver aí ele vai é identificar que contém lá o meu o formato né contém ali o nome do meu ator deixa eu ver aqui ó aqui ó ele retornou verdadeiro aqui na função format ele mostra que os valores e aqui o Jason mesma coisa então as funções ela vem justamente elas na verdade vão vir para ajudar no controle e manipulação dos dados para você manipular as informações ou fazer o controle

---

← [Expressões e Operadores](../m08-controle-de-execucao-do-workflow/dp07-m08-a07-expressoes-e-operadores.md) · [Controle de Execução](../m08-controle-de-execucao-do-workflow/dp07-m08-a09-controle-de-execucao.md) →
