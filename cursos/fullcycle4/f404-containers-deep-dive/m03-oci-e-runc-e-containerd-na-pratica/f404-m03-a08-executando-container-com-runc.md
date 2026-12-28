---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Containers Deep Dive"
modulo: "OCI e Runc e Containerd na prática"
aula: 8
titulo: "Executando container com runc"
duracao: "07:17"
status: transcrita
conteudo_id: 14584
video_id: "9dcfd0d1-a696-4830-a16d-a8fba6886363"
temas: []
---

# Executando container com runc

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Containers Deep Dive](../f404-containers-deep-dive.md) › [OCI e Runc e Containerd na prática](f404-m03-oci-e-runc-e-containerd-na-pratica.md)

← [Instalando e configurando o runc](../m03-oci-e-runc-e-containerd-na-pratica/f404-m03-a07-instalando-e-configurando-o-runc.md) · [Tutorial de instalação e execução do runc](../m03-oci-e-runc-e-containerd-na-pratica/f404-m03-a09-tutorial-de-instalacao-e-execucao-do-runc.md) →

## Transcrição

**[00:00]** Bom, pessoal, no nosso vídeo anterior, o que a gente fez no final das contas? A gente gerou esse nosso arquivo de especificação com o JSON, a gente fez a instalação do runc, e agora a gente vai seguir aqui para fazer a execução do nosso container. Eu estava no config.json no vídeo anterior, mas eu acho que vale a pena eu falar uma coisinha antes de a gente executar esse container, tá? Que é o seguinte, se você olhar aqui, tá? Nessa parte de mounts, isso aqui a gente vai falar um pouquinho mais pra frente, tá? Se você olhar, olha só que interessante. Dentro desse mounts aqui, você vai ver que eu tenho um destination chamado barra proc, o type é proc e o source é proc.

**[00:51]** O que isso significa, pessoal? Que quando nós formos executar esse container, ele vai montar o barra proc do meu Linux dentro desse container. Não sei se você percebeu, mas dentro da pasta ali que a gente executou, nós não tivemos, estava em branco aquele barra PROC ali. Por quê? Não tem nenhuma montagem. Essa pasta, ela é extremamente importante para a gente conseguir ter acessos aos dados do sistema operacional, do kernel e tudo mais. Mesma coisa, como barra DEV aqui também, tá? Então, a gente vai falar sobre sistemas de arquivos, mas se você olhar, a gente vai ter aqui, ó, o tmpfs, tá? Que é um outro tipo de sistema de arquivo, que é um sistema de arquivos temporários aqui pra gente.

**[01:38]** Mesma coisa aqui, ó, do devpts, tá? Mesma coisa com o shm, mesma coisa com o mq, que também é um pseudossistema de arquivo, tá? O barra sys, né, que é um sysfs, que é o sistema de arquivos, ele é bem parecido com o barra proc, mas ele mostra as coisas de uma forma mais organizada. Então, esses caras aqui, a gente vai falar, principalmente principalmente quando nós formos trabalhar ali com sistemas de arquivos que eu quero dar um overview. A nossa ideia não é mergulhar fundo em sistemas de arquivo, foge um pouco do que a gente espera aqui desse curso, mas o principal ponto é que eu quero que você entenda é que quando você tem a imagem de um container com todos os arquivos lá, como a gente viu, com aquele rootfs, o que aquilo significa? Que são apenas past todos os arquivos lá, como a gente viu, né, com aquele rootfs, o que aquilo significa?

**[02:27]** Que são apenas pastas com arquivos dentro. Mas, para um sistema operacional rodar, você precisa ter acessos a recursos do kernel ali do Linux. E, para isso, você precisa conseguir montar esses volumes ali dentro, tá? E é por conta disso que a gente coloca esses sistemas de arquivo temporário, pseudo sistemas de arquivos, para a gente conseguir ter acesso a esses recursos e a nossa máquina rodar brilhantemente, vamos dizer assim, tá? Então, se você olhar aqui, ó, configuração de namespaces, né? Lembra que os namespaces, eles fazem o isolamento? Então, ó, isolamento dos processos, da rede, Cgroup aqui, ó, e aqui são os caminhos que ele acaba trabalhando, tá? E é importante você saber que existe alguns caminhos, inclusive, nas montagens que são read-only também, exatamente pra gente não conseguir afetar o host ali do sistema operacional.

**[03:25]** Então, tem bastante coisa aqui, galera. Não quero me aprofundar especificamente nisso, mas saiba que esse tipo de coisa é o que vai ser a especificação que o run-c vai ler para o container ser executado. E essa especificação é padronizada utilizando ali os padrões do Open Containers que a gente já falou. Fechou? Então vou sair desse cara agora. E agora a gente vai fazer o que no final das contas? Nós vamos executar e criar o nosso container. Como que eu vou fazer isso? Eu vou dar um sudo, tá? run c, run meu container aqui pra mim. O que que vai acontecer aqui na hora que eu fizer isso aqui, galera? Ele vai fazer a execução desse cara partindo do princípio que o meu config.json ele está configurado. Um ponto importante que você deve estar se perguntando é como ele sabe aonde está a pasta, tá? está configurado. Um ponto importante que você deve estar se perguntando é como ele sabe aonde está a pasta do meu rootfs, onde que ele vai executar.

**[04:33]** No config.json, se você olhar, lá tem um parâmetrozinho ali que está rootfs, que é o path que ele vai executar. Então, eu vou rodar agora aqui, tá? A sudo runc run meu container. E se você olhar aqui, eu já estou no shell agora desse cara. Perceba como aqui mudou, tá? E ele entrou no sh. Por que ele entrou no sh? Porque no config.json a gente falou que era o nosso comando de entrada, tá? Então, se eu listar agora aqui, eu tenho todo bonitão. Se eu dar um lsproc aqui, por exemplo, olha só, está montado, tá? As nossas coisas agora aqui do nosso sistema operacional. Mas esse cara aqui, ele foi montado em tempo de execução, tá?

**[05:23]** Mesmo esquema aqui, ó, sys, tá? Então todos esses caras aqui, a gente consegue ter dados que são importantes pra esse container executar, mas que estão fazendo ligação com o meu sistema operacional pai, aqui nesse caso. Eu vou criar uma nova aba aqui pra mim, tá? Por quê? Porque agora eu vou dar um executar sudo runc list e olha só que interessante, ele tá trazendo aqui pra mim o meu container rodando, o pid running, tá? A bundle e aqui o created aqui pra mim. Se eu também dar um ps ao x grep meu container, a gente vai poder ver, né, o...

**[06:13]** a execução aqui do nosso container, né? E daí ele gera os processos tudo certinho aqui pra gente. Então a gente consegue ver, tá, que esse container realmente está em execução. Como que eu paro aqui nesse caso esse container? Você pode dar um sudo runc kill meu container. Se eu fizer apenas isso, olha só que interessante. Meu container ainda está rodando. O que você tem que fazer é que na hora que você dá um kill, você manda o sinal de matar o container. Então, eu dou um kill aqui na frente. Quando eu rodar, o meu container agora acabou. Não está sendo mais executado. Fechou? Então, com esse vídeo, a gente termina a parte onde nós estamos executando o container utilizando o run c.

**[07:06]** Próximo vídeo, a gente vai continuar e fazer isso utilizando o container d. Fechou? Um grande abraço para você e até o nosso próximo vídeo.

---

← [Instalando e configurando o runc](../m03-oci-e-runc-e-containerd-na-pratica/f404-m03-a07-instalando-e-configurando-o-runc.md) · [Tutorial de instalação e execução do runc](../m03-oci-e-runc-e-containerd-na-pratica/f404-m03-a09-tutorial-de-instalacao-e-execucao-do-runc.md) →
