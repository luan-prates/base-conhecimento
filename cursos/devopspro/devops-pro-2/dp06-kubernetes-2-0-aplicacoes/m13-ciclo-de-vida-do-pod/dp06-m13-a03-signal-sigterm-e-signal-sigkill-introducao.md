---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Ciclo de Vida do Pod"
aula: 3
titulo: "Signal SIGTERM e Signal SIGKILL - Introdução"
duracao: "05:38"
status: transcrita
conteudo_id: 797
video_id: "8ec656fe-79e3-468d-98d7-97b53947b959"
temas: []
---

# Signal SIGTERM e Signal SIGKILL - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Ciclo de Vida do Pod](dp06-m13-ciclo-de-vida-do-pod.md)

← [Os Ciclos de vida do Pod e dos Containers](../m13-ciclo-de-vida-do-pod/dp06-m13-a02-os-ciclos-de-vida-do-pod-e-dos-containers.md) · [Signal SIGTERM e Signal SIGKILL - No Kubernetes](../m13-ciclo-de-vida-do-pod/dp06-m13-a04-signal-sigterm-e-signal-sigkill-no-kubernetes.md) →

## Conteúdo

Link para o repositório do projeto simulador do caos

https://github.com/KubeDev/simulador-do-caos

## Transcrição

**[00:00]** Bom, agora que você sabe como é que é o ciclo de vida de execução do pod dos containers no Kubernetes, vamos falar um pouquinho sobre a execução dos nossos processos de uma forma geral e os sinais que o sistema operacional pode enviar para a nossa aplicação. Basicamente, existem dois sinais aqui que a minha aplicação pode receber, o signTerm e o signQueue. O signTerm é um sinal que o sistema operacional envia para a aplicação avisando, olha, você vai ser encerrado, eu vou encerrar você para poder liberar recursos computacional, memória, CPU, enfim, ou qualquer outro motivo, essa aplicação vai ser encerrada e envia o Sign Term. E aí, assim que você recebe esse sign-term na sua aplicação, você tem um tempo para encerrar o seu processo, a sua aplicação, de maneira mais elegante, vamos dizer assim.

**[00:56]** Você consegue fechar a conexão com o banco de dados, você consegue encerrar ali as requisições que você já está processando. Esse momento é onde você vai encerrando o que é necessário da sua aplicação para que ela seja encerrada sem ter ali um impacto imediato, certo? Já o SignKill, ele é, cara, é a força bruta, brother. Sabe quando vem aquele cavalo, dá um coice assim, pá! E tu desmaia, apaga naaga na hora então é mais ou menos isso é o coice ali na tua aplicação brother então a aplicação ela vai ser encerrada naquele exato momento na força bruta e aí você não vai liberar nada você não tem como tratar nada disso normalmente o sine kill ele é utilizado quando é um encerramento emergencial ou quando a aplicação não responde corretamente ao SignTerm e não libera os recursos e é encerrada.

**[01:53]** Normalmente o sistema operacional envia o SignTerm, depois de um tempo, caso não seja encerrado, ele vai lá e envia o SignQ. E no Kubernetes a gente vai ver que isso acontece também. Para a gente ver um pouquinho mais na prática e ficar mais claro isso, vamos ver aqui um exemplo prático com a nossa aplicação simulador do caos. Eu vou abrir aqui o VS Code. E o simulador é justamente aquele projeto que eu criei aqui para ajudar você a entender mais sobre esses momentos caóticos na aplicação escrita aqui em TypeScript e aqui basicamente no server.ts eu tenho um tratamento, eu tenho uma tratativa em relação ao signTerm, sempre que o processo receber esse sinal aqui o signTerm você vai fazer isso aqui olha, sempre que o processo receber esse sinal aqui, o signTerm, você vai fazer isso aqui.

**[02:47]** Eu botei aqui um timeout para ele dar uma atrasada aqui no processo, para a gente simular aqui ele fazendo o processo de encerramento e eu tenho aqui o log e ele fazendo aqui um exit. Eu poderia encerrar banco de dados caso tivesse aqui servidor web e por aí vai esse sign-term-seconds eu passo através de uma variável aqui de ambiente por padrão ele utiliza aqui 20 segundos, certo? então vamos fazer o seguinte, vamos rodar aqui essa aplicação deixa eu ver aqui se eu tenho o o TypeScript né beleza tenho aqui é ele já deixa eu ver se ele já fez aqui a criação para mim o melhor a transpiração deixa eu ver aqui até esse ser ele vai fazer aqui o processo para mim a não tem que primeiro botar aqui o npm install e baixar aqui os pacotes aqui ó foi agora eu vou botar aqui o tsc para fazer a transpiração beleza aqui ó e já converteu aqui pra mim e eu vou fazer o seguinte eu vou executar aqui agora na o node dist server, roda aqui, aqui ó, e tá na porta 30 mil, se eu abrir aqui, deixa eu ver aqui, localhost, deixa eu pegar aqui, 30 mil, tá aqui rodando a aplicação. Se eu agora executar num outro terminal aqui, ó, um terminal aqui ó um ps-aux para verificar que os meus processos eu tenho aqui em algum lugar o Node sendo executado deixa eu pegar aqui cadê cadê cadê cadê cadê aqui ó Node.dsh server é esse

**[04:38]** aqui o meu processo eu vou fazer o seguinte eu vou executar aqui um que o na para esse processo para ele enviar aqui o sign term que eu executar aqui ó beleza que que ele vai fazer aqui ó a lá encerrando o processo ele dá aquele time aí de 20 segundos encerra o processo e aí beleza ó matou aqui aplicação. Agora eu vou executar aqui de novo. Servidor rodando. Ok. Vou executar aqui o aux. E aí eu tenho aqui o processo de novo. E agora eu vou fazer o seguinte. Eu vou executar aqui o kill novamente, mas passando aqui o menos 9. Que aí, cara, ele vai botar o sign kill. Ele vai matar aqui direto a aplicação. E aí a aplicação, olha lá, ela não tem nem como responder.

**[05:26]** Ela fala, olha, foi encerrado. Então, essa é a diferença entre o Sign Term e aqui o Sign Kill. E isso é o impacto que você tem aqui na sua aplicação ou em qualquer processo que você está trabalhando.

---

← [Os Ciclos de vida do Pod e dos Containers](../m13-ciclo-de-vida-do-pod/dp06-m13-a02-os-ciclos-de-vida-do-pod-e-dos-containers.md) · [Signal SIGTERM e Signal SIGKILL - No Kubernetes](../m13-ciclo-de-vida-do-pod/dp06-m13-a04-signal-sigterm-e-signal-sigkill-no-kubernetes.md) →
