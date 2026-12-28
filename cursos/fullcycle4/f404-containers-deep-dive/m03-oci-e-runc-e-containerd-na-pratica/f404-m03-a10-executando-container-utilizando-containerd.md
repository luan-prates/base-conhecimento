---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Containers Deep Dive"
modulo: "OCI e Runc e Containerd na prática"
aula: 10
titulo: "Executando container utilizando containerd"
duracao: "06:21"
status: transcrita
conteudo_id: 14585
video_id: "0e4b7215-9303-4729-b208-c210683e5287"
temas: []
---

# Executando container utilizando containerd

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Containers Deep Dive](../f404-containers-deep-dive.md) › [OCI e Runc e Containerd na prática](f404-m03-oci-e-runc-e-containerd-na-pratica.md)

← [Tutorial de instalação e execução do runc](../m03-oci-e-runc-e-containerd-na-pratica/f404-m03-a09-tutorial-de-instalacao-e-execucao-do-runc.md) · [Tutorial de execução do containerd](../m03-oci-e-runc-e-containerd-na-pratica/f404-m03-a11-tutorial-de-execucao-do-containerd.md) →

## Transcrição

**[00:00]** Bom, pessoal, no vídeo anterior, o que a gente fez? Nós executamos o nosso container ali com o runc, legal? Então, a gente tem esse cara, né? Vou remover aqui o rootfs. Ah, eu tenho que dar um sudo, né, para remover. Vou remover também o meu config.json. Agora, a gente vai fazer a mesma coisa que a gente fez, mas utilizando o container d, tá? O container d, ele é um cara um pouquinho mais de alto nível do que o runc e é o cara que o docker utiliza, tá? Então, nesse caso aqui, o que que eu vou fazer? Eu vou dar um sudo ctr tasks, tá? list. Então, aqui na realidade, o que que ele tá fazendo? Ele vai trazer cada tarefa, que é um container que está sendo executado no container.d, tá? A primeira coisa, eu vou iniciar o container.d, então eu vou dar aqui um sudo, apesar que eu acho que ele já tá iniciado, tá? Na instalação eu acho que ele a...

**[01:02]** eu acho que ele já iniciou, mas eu vou dar aqui um start container d só pra garantir beleza já apaguei o root fs maravilha também, e agora o que a gente vai fazer nós vamos dar um pull da imagem tá, que a gente quer que é a do alpine se você perceber, tá, olha só como é que a coisa agora, ela está num nível um pouco mais acima. Por quê? A gente vai dar um pull na nossa imagem e já vai executar esse cara. Então, a gente não vai precisar criar um diretório, extrair a imagem dentro desse diretório, gerar um arquivo de configuração para depois executar o container, tá? Perceba que o runC, ele é mais baixo nível e a gente tem que fazer as coisas mais manualmente, tá?

**[01:49]** O containerD, ele é diferente. Então, nesse caso aqui, olha só, eu vou dar um sudo, tá? Deixa eu copiar aqui só pra não ter perigo de eu escrever qualquer coisa errada, tá? Mas basicamente, olha só, o containerD, que é esse ctr, é o comando do containerd, ele tá dando um image pool e baixando a imagem do Alpine. O que que esse docker aqui tem a ver? Na realidade, o docker está aí porque é onde a imagem do Alpine está guardada, que é no repositório de imagens aqui. Nesse caso, está hospedado no docker.io, que fica lá no Docker Hub, tá? Mas essa imagem poderia estar em qualquer container registry aí nesse nosso caso, tá? Então, perceba que agora, aqui com o container D, eu já não preciso baixar a imagem, tá? Fazer a descompactação e jogá-la dentro de um arquivo. A coisa já funciona um pouco melhor.

**[02:48]** Então aqui, ó, ele baixa, perceba aqui, ó, que nós temos os layers que ele acaba baixando, legal? E agora que ele fizer isso, o que eu vou fazer? Eu vou executar esse cara. Então eu vou dar um todo, tá? CTR do container de run, menos menos RM, é quando eu sair desse cara, ele vai remover automaticamente esse container, menos T, que vai nos permitir aqui também trabalhar, e agora eu vou ter que passar o caminho, né? Isso que eu não queria fazer na mão. docker.io barra library, library alpine 2.latest aqui pra mim, vou escolher o nome do meu container, que eu vou chamar ele de meu container barra bin barra sh que é o comando que ele vai executar na hora que o nosso container funcionar então vou entrar aqui nesse cara e olha só, novamente estamos com o container em execução ls proc aqui pra gente pode ver que ele teve a montagem aqui também.

**[03:50]** Se você perceber, foi muito mais fácil e automático, vamos dizer assim, rodar o nosso container utilizando o container d. Por quê? Porque o container d eu dou um pull e eu executo o container. E se você perceber, é quase que idêntico como o Docker trabalha. Você dá um pull, ele baixa a imagem num registry local, e quando você dá um run aqui, o que ele vai fazer? Ele vai executar o container. Então dá para você perceber que o run C é mais manual, é uma coisa mais baixo nível. O container D é mais alto nível, pra você não precisar fazer aquilo tudo manual e o docker, ele tem o docker de que roda em cima desses caras, trazendo um monte de outros recursos aí também tá, então isso é importante você se ligar, se eu for aqui numa outra aba, tá e eu rodar sudo ctr tasks list agora aqui pra mim, você vai ver o meu container sendo executado aqui pra mim, tá? Pra eu parar esse cara, né? Eu vou dar um ctr task queue, legal? Vou mandar um sinal, signal, sig queue aqui pra esse cara meu container e agora, em tese, ele já matou o meu container galera eu espero que você tenha entendido a ideia principal dessa parte prática toda que a gente tá colocando que é mostrar pra você todo esse caminho dos containers e, nesse caso, eu estou fazendo uma comparação direta com o Docker

**[05:32]** porque é a ferramenta que é a mais utilizada aí do mercado. A gente já falou sobre outros containers runtime, inclusive a gente falou sobre Podman e coisas desse tipo, mas se você olhar nessa perspectiva que eu estou colocando, perceba que nós temos containers rodando também, mas que o Docker, no final das contas, ele foi um grande empacotador, gerando um toolkit para o desenvolvedor também. Então, ele tem muitos recursos e que facilitam a execução e gerenciamento dos containers, fechou? Espero que você tenha curtido essa parte prática, tá? E vamos seguir em frente porque tem mais algumas coisas pra gente ver, pra gente conseguir terminar esse nosso curso aqui, fechou? Um grande abraço e é isso aí.

---

← [Tutorial de instalação e execução do runc](../m03-oci-e-runc-e-containerd-na-pratica/f404-m03-a09-tutorial-de-instalacao-e-execucao-do-runc.md) · [Tutorial de execução do containerd](../m03-oci-e-runc-e-containerd-na-pratica/f404-m03-a11-tutorial-de-execucao-do-containerd.md) →
