---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Testcontainers"
modulo: "Reuso de containers"
aula: 2
titulo: "Problemas ao utilizar reuso em testes paralelos"
duracao: "07:38"
status: transcrita
conteudo_id: 17066
video_id: "92281276-a199-4f36-92ce-4d3270017aea"
temas: []
---

# Problemas ao utilizar reuso em testes paralelos

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Testcontainers](../f412-testcontainers.md) › [Reuso de containers](f412-m07-reuso-de-containers.md)

← [Reuso básico de containers](../m07-reuso-de-containers/f412-m07-a01-reuso-basico-de-containers.md) · [Reuso avançado com testes paralelos](../m07-reuso-de-containers/f412-m07-a03-reuso-avancado-com-testes-paralelos.md) →

## Transcrição

**[00:01]** Nesta aula, nós vamos falar sobre a execução dos testes utilizando o reuso que nós aprendemos na aula anterior, porém fazendo a execução desses testes de modo assíncrono. No ambiente síncrono que nós fizemos na última aula, tudo é lindo, maravilhoso, porque cada arquivo executa por vez. Mas, até mesmo no DNA do JavaScript, se eu fizer uma execução padrão, sem passar aquela opção que eu tinha passado na aula anterior do pullOptionsForkSingleFork Ele vai executar os dois ao mesmo tempo e nós teremos algumas surpresas em relação a esse withReuse. O comportamento não vai ser conforme o esperado. E isso vai acontecer independente se seja JavaScript ou qualquer outro stack. Se você executa os seus testes de forma paralela, vai acontecer isso. Então, considerando que nós temos zero containers criados, Temos mais de um teste utilizando o if-reuse, então os dois arquivos estão com o if-reuse como estava na última aula. Vamos executar de forma convencional. Os dois são executados ao mesmo tempo e passaram. Agora vamos olhar o que temos aqui. E temos dois containers do Postgres. Mas como assim?

**[01:32]** não era para fazer o reuso, era para ter apenas um container. Na teoria, sim. Porém, quando nós temos... Vamos pegar aquele diagrama da última aula. Quando nós temos dois testes sendo executados ao mesmo tempo, com reuso, esse container não existindo, pense que teremos duas execuções paralelas do teste containers que vão gerar o hashing e vai ser verificado se existe um container com aquele hashing. As duas execuções ou mais que eu possa ter, que eu posso trabalhar com workers, eu posso ter três, quatro, cinco workers e eles vão executar cinco testes em paralelo a todo momento.

**[02:22]** todos eles vão ver que não existe container com esse hashing. Então todos acabam criando. Então, esse comportamento, se nós não fizermos uma mudança, que é o que nós vamos ver na próxima aula, nós vamos acabar tendo isso aqui. E isso pode ser um problema dependendo tanto de testes paralelos que você executa ou do número de ferramentas que estão subindo. Porque considerando que aqui eu só tenho o Postgres, mas em outros momentos eu poderia estar subindo quatro, cinco containers, nós poderíamos ter facilmente aqui 20 e 30 containers ao mesmo tempo, mesmo utilizando o reuso. É importante ter a ciência que isso está acontecendo. Beleza. E se eu chegar aqui agora e rodar novamente os meus testes? Agora foi muito rápido. Antes tinha demorado 3 segundos cada um, agora no agregado demorou apenas 676 milissegundos, menos de 1 segundo.

**[03:28]** Como que foi esse reúso aqui? Nós temos esses dois containers, inclusive verificando aqui a parte de labels, nós vamos ver que eles têm o mesmo container hash. Vamos verificar o outro. Tá vendo? É o mesmo. Começa com C98 e termina com 64. O que o testContainers vai fazer é tentar encontrar um com o mesmo hash. Então, o primeiro que ele achar na listagem é que ele vai utilizar. Então, nesse caso, considerando essa ordem, ele vai utilizar esse primeiro aqui e esse segundo está rodando, mas não está fazendo nada. Então, seria assim que iria acontecer. Mas vamos fazer um outro teste.

**[04:25]** Eu vou selecionar esses dois containers, não vou excluí-los, porque senão nós voltaríamos ao mesmo cenário anterior. Eu vou apenas parar esses dois containers. Agora, vamos pedir novamente para o Vitest executar. E agora aconteceu um erro. Vamos pegar desde aqui de cima. Então, ele mostrou um erro para o arquivo 2, Um erro de http code 304 container already started. Ou seja, container já iniciado. Os testes do arquivo 1 passaram. Nós podemos ver aqui que os 5 testes passaram demorando 900 milissegundos. Ele demorou um pouco mais porque ele teve que iniciar o container. Olha só o que temos aqui. Apenas o container 1 foi iniciado agora.

**[05:25]** Mas o que acontece é que nesse cenário em que eu já tenho container existente, que seria exatamente este aqui, imagina que nós temos um docker ps, sendo executado pelo teste container, ele identificou que tem um container com o id 1, 2, 3. Porém, o outro teste também está fazendo essa verificação, então ele identificou também 1, 2, 3 Só que esse primeiro, ele executou o primeiro, às vezes pode ser o contrário, o arquivo 2 executou o primeiro, é paralelo Isso é completamente instável, mas o primeiro que conseguir fazer um docker start vai ter sucesso porque ele vai dar continuidade aos seus testes. O problema é que o segundo vai tentar fazer o docker start e aquele erro justamente aconteceu por isso. Porque se eu tentar fazer um docker start em um container que já está iniciado, ele retorna que aquele container já foi iniciado. Então, isso também é um outro problema.

**[06:41]** Nesse ambiente que eu tenho agora, se eu rodar novamente os testes, os dois vão passar, porque o container já está iniciado. Então, ambos vão apenas usar a instância já existente. Agora, quando eu tenho um container de reuso, que já existe e ele vai ser iniciado por uma ou mais, uma vai conseguir iniciar e as outras não. Eu não vou fazer a solução Nesta aula, só quero alertar para esse problema, que é um problema comum justamente por conta desse paralelismo. Nós vamos adicionar um comportamento inteligente usando nada de teste containers em si. Na verdade, usando apenas os artifícios da própria linguagem de programação, nós conseguimos fazer esse contorno. Então, nós devemos tomar cuidado para, se acontecer esse erro, nós já sabemos do que se trata.

---

← [Reuso básico de containers](../m07-reuso-de-containers/f412-m07-a01-reuso-basico-de-containers.md) · [Reuso avançado com testes paralelos](../m07-reuso-de-containers/f412-m07-a03-reuso-avancado-com-testes-paralelos.md) →
