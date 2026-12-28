---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Containers Deep Dive"
modulo: "Sistemas de arquivos"
aula: 2
titulo: "Entendendo tmpfs e procfs"
duracao: "06:49"
status: transcrita
conteudo_id: 14588
video_id: "c68ad6fb-cdd2-498a-a894-28cd3a23b871"
temas: []
---

# Entendendo tmpfs e procfs

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Containers Deep Dive](../f404-containers-deep-dive.md) › [Sistemas de arquivos](f404-m04-sistemas-de-arquivos.md)

← [Sistemas de arquivos](../m04-sistemas-de-arquivos/f404-m04-a01-sistemas-de-arquivos.md) · [Sys, mqueue e debugfs](../m04-sistemas-de-arquivos/f404-m04-a03-sys-mqueue-e-debugfs.md) →

## Transcrição

**[00:00]** Bom, pessoal, no vídeo anterior eu dei uma pequena introdução para você entender essa ideia dos sistemas de arquivos, principalmente que os containers aí rodam. Então, nesse caso aqui, vamos lá. Quando um container é criado, algumas pastas são montadas em tempo de execução, como barra dev, barra run, barra tmp, barra sys, barra proc e etc. E agora eu quero falar sobre esse cara aqui, que é o tmpfs. Eu não sei, eu acho que o nome já sugere algo aí para você, tá? Então, o tmpfs é um sistema de arquivos temporário que armazena os dados na memória ao invés de armazená-los no disco. Isso faz com que o acesso seja muito mais rápido, mas os dados são perdidos quando o sistema é desligado ou o container é reiniciado. Então, olha só que interessante, pessoal. Por exemplo, toda vez que eu executo um container e eu tenho que executar programas ou tenho que fazer um monte de coisa, normalmente é na pasta dev e na pasta tmp, onde muitos arquivos são gerados ali, tá? São arquivos temporários são arquivos que a gente precisa no momento de execução dos nossos processos e coisas desse tipo, tá?

**[01:14]** Agora, pensa o seguinte como eu tenho o tmpfs, tá? Significa que é um sistema de arquivos temporário, tá? E ao invés dele ficar armazenando tudo aquilo em disco, ele guarda tudo em memória. Então, toda vez que eu preciso ter um acesso muito rápido, né? Ao invés de eu bater no disco, eu bato na memória, o meu container ele roda e eu tô feliz ali, super contente que eu tenho uma ótima performance, dados tão acessados na memória, né? Mas, novamente, como isso é em memória, né? O que que acontece se o container morre, né? Se ele é reiniciado, a gente perde essa informação porque acabou ali a história. E é por isso, tá, pessoal, que é importantíssimo a gente entender sempre que uma coisa é a gente ter a imagem de um container, outra coisa é a gente ter um container em execução. A imagem de um container é como se fosse um snapshot dos arquivos originais que existem ali quando eu tenho um container em execução todos os arquivos que estão sendo gerados ali o que vai acontecer?

**[02:19]** eles podem ser perdidos porque eles não estão na imagem original a gente teve mudança de estado, tá? E para que essa mudança de estado seja mais rápida, principalmente em pastas que a gente precisa ter acesso muito fácil, muito rápido, como a pasta TMP, por exemplo, ao invés de a gente ficar guardando isso em disco, a gente bota isso na memória. Então, o tmpfs vai servir exatamente para esse caso. Então, é importante você entender esse cara. Um outro cara... Aqui está o exemplo, né? Passas, barra run, barra dev, barra tmp, esses caras aí normalmente são utilizados. Agora, existe um outro cara, conhecido também, chamado de PROC ou PROCFS, de PROC File System também.

**[03:12]** Quando toda vez que a gente fala em sistema de arquivos, a gente tem a ideia de que sistemas de arquivos é um local onde eu tenho arquivos armazenados. E faz sentido, tá? Mas existem sistemas de arquivos é um local onde eu tenho arquivos armazenados. E faz sentido, tá? Mas existem sistemas de arquivos que são mais especiais, que eles acabam representando pontos importantes do sistema operacional, tá? Especificamente sobre o PROC, né? O PROC FS. O que isso aí significa? Que ele é um pseudo sistema de arquivos, porque não é um cara que fica gravando arquivos, tá? Mas ele fornece para a gente uma interface para acessar as informações do sistema operacional e os processos em execução, tá? Ele permite que os nossos processos, eles tenham mais detalhes do kernel e ele consiga monitorar o estado do sistema, como memória, CPU e os dispositivos que são conectados.

**[04:08]** Então, galera, toda vez que a gente falar no PROC, eu dei vários exemplos ali, fiz um LS, todo momento que a gente rodou um sistema, um container ali em execução, se você perceber, quando o container, quando a gente baixou aquele rootfs, ele estava vazio, quando a gente executou o container, ele fez uma montagem. Aquela montagem ali, ela é muito importante por quê? Porque aquilo ali é uma montagem de um sistema, que nesse caso é temporário, está fazendo uma interface com o nosso kernel. Então, ele está acessando, basicamente, as informações do kernel do sistema operacional. E isso, para a gente, é importante. O porquê, principalmente? Porque, normalmente, quando a gente fala do PROC, a gente está falando em processos, tá?

**[04:56]** E o que acontece quando a gente executa um container? Nós precisamos gerenciar os processos em execução, tá? Mas, mais do que isso, a gente precisa executar e gerenciar esses processos de execução, mas com as nuances que a gente precisa para um container, que nesse caso é respeitando os nossos namespaces que vão nos possibilitar fazer o quê? Isolar e fazer que a gente veja apenas os processos em execução pra que o container, ele não tenha perigo, né, de afetar os recursos do sistema operacional, tá? Então, toda vez que a gente tá falando no PROC, tá, principalmente a gente consegue ter dados específicos que monitoram o estado do sistema operacional de forma geral.

**[05:45]** Então, por exemplo, se você dá um barra proc, barra cpu info, você vai ter dados, por exemplo, acesso à nossa CPU e coisas desse tipo. Então, normalmente, a pasta mais comum ali é o barra proc, que esse cara é montado. Então, é importantíssimo você saber que existe esse cara. Provavelmente, se você já trabalha com Linux, já faz um bom tempo, né? Principalmente quando eu tô falando do PROC, né? Essa pasta barra PROC, pra você provavelmente é mel na chupeta, não é nenhuma novidade, tá? Mas pra quem não conhece de Linux ou não tem um aprofundamento e coisas desse tipo acaba não entendendo inclusive as principais pastas do Linux, do sistema operacional essa PROC ela é muito importante realmente, eu tenho acesso é uma interface de arquivos pra eu conseguir principalmente gerenciar os processos ter acesso a tudo que está acontecendo ali no meu sistema beleza?

**[06:46]** próximo vídeo a gente vai continuar com esses caras vamos nessa

---

← [Sistemas de arquivos](../m04-sistemas-de-arquivos/f404-m04-a01-sistemas-de-arquivos.md) · [Sys, mqueue e debugfs](../m04-sistemas-de-arquivos/f404-m04-a03-sys-mqueue-e-debugfs.md) →
