---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Containers Deep Dive"
modulo: "Introdução ao mundo dos containers"
aula: 5
titulo: "Isolamento de recursos com namespaces e cgroups"
duracao: "07:22"
status: transcrita
conteudo_id: 14562
video_id: "4e60f9db-2be9-4dc7-b4c8-f129e99df752"
temas: []
---

# Isolamento de recursos com namespaces e cgroups

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Containers Deep Dive](../f404-containers-deep-dive.md) › [Introdução ao mundo dos containers](f404-m01-introducao-ao-mundo-dos-containers.md)

← [Containers vs Maquinas virtuais](../m01-introducao-ao-mundo-dos-containers/f404-m01-a04-containers-vs-maquinas-virtuais.md) · [Criando ambiente isolado com unshare](../m01-introducao-ao-mundo-dos-containers/f404-m01-a06-criando-ambiente-isolado-com-unshare.md) →

## Transcrição

**[00:00]** Bom, pessoal, no vídeo anterior a gente falou sobre containers, máquinas virtuais, as principais diferenças, a gente viu que eles podem ser utilizados e são utilizados muito em conjunto, tá? Mas agora chegou a hora de a gente começar a descer um pouco o nível pra gente falar sobre isolamento de recursos, tá? Que é uma das principais características que um container precisa pra poder ser executado, legal? Então vamos nessa. Para que um container possa ser executado com segurança, inclusive, precisamos de mecanismos para garantir o isolamento dos recursos e processos, tá? E para isso existe algo que a gente chama de namespaces, tá? Namespaces é um recurso que a gente tem no Linux que a gente consegue fazer um isolamento ali dos nossos processos, tá?

**[00:50]** Então, o que acontece? É a principal tecnologia por trás dos containers para realizar o isolamento. Então, toda vez que você pensar em isolamento no container, a primeira palavra que eu quero que você pense é namespace. Uma tecnologia realmente que foi desenvolvida pra você fazer isolamento, principalmente ali de processos, tá? Como é que ele funciona? A gente consegue isolar diversos tipos de coisa com namespaces. A gente consegue isolar os PIDs, né? Eu acredito que você já tenha percebido toda vez que você tem um processo, esse processo ele tem um ID, né? Então eu consigo isolar esses meus processos. Eu também consigo isolar interfaces, tá? Para trabalhar com rede. Eu consigo também isolar sistemas de arquivos, tá?

**[01:40]** Quando eu vou montar, por exemplo, um sistema de arquivos. Eu consigo também isolar a parte de UTS, que a gente chama, que é o isolamento dos nomes dos hosts. Eu consigo também fazer isolamento da comunicação entre os processos. Existe algo, principalmente quando a gente está desenvolvendo softwares, esses softwares têm dependências de outros processos, a gente faz chamadas para outros processos e isso é chamado de IPC que é Inter Process Communication inclusive toda vez que você está por exemplo, utilizando uma linguagem de programação, você precisa fazer I.O.U. ou qualquer coisa desse tipo você vai perceber que por trás dos panos é gerado um file descriptor.

**[02:27]** Esse file descriptor é registrado lá no kernel e daí o kernel vai fazer essas execuções, vai poder inclusive chamar outros processos e retornar o resultado ali daquela chamada que você fez. E também você consegue fazer isolamento de identidades de usuário. Então, perceba que a parte de namespaces é algo realmente complexo, tá? Não é algo, ah, deixa eu isolar. Não, existem diversas configurações para você conseguir fazer isolamento, tá? Então, por isso que essa tecnologia é tão importante, porque eu consigo isolar a rede, eu consigo isolar sistema de arquivos porque eu consigo isolar a rede, eu consigo isolar sistema de arquivos, eu consigo isolar meus processos, eu consigo isolar um monte de coisa que vai nos ajudar. Legal? Então, esse aí é o nosso primeiro ponto quando a gente fala de isolamento de processos, principalmente trabalhando com namespace. Porém, nós temos um outro cara aqui que é chamado de cgroups, tá?

**[03:29]** Que, né, cgroups significa control groups, tá? Também, o cgroups é um recurso do kernel do Linux que permite a gente limitar, monitorar e isolar o uso de recursos de processo. Então, olha só que interessante. Eu acho que está começando a fazer sentido para você. Eu crio um namespace que roda um processo, aí eu posso criar um grupo que eu limito esse processo para poder ser executado. Então, eu consigo isolar, por exemplo, CPU, eu consigo fazer isso também com memória, eu consigo fazer isso com disco, eu consigo fazer isso com rede também. Então olha só que interessante. Eu tenho namespaces que trabalham com os meus processos, eu tenho cgroups que calibra o quanto desses meus processos e esses recursos que vão poder ser utilizados ali pra gente.

**[04:25]** Legal? Então é mais ou menos dessa forma que funciona a dinâmica. Eu tenho um Cgroup, que eu criei um grupo, né? Nesse caso eu chamei esse Cgroup de meu grupo, tá? My group, Cgroup, tá? E eu estou falando que esse grupo, ele permite a execução da utilização de 50% de um CPU e com 100 megas de memória. Então vamos imaginar que eu criei um grupo. É basicamente isso que acontece. Aí do outro lado, eu criei um namespace. E esse meu namespace tem ali um processo 1. Aí o processo 1 tem um filho que gera o processo 2. Tem outro filho que gera o processo 2, tem outro filho que gera o processo 3, aí o processo 3 tem um outro filho que gerou o processo 4, e eu tenho ali um processo 5 que já é filho direto do meu processo 1. Perfeito?

**[05:18]** Então, essa que é a ideia aqui de um namespace. Eu vou trabalhando e cada software que eu vou executando, ele vai gerando diversos processos, né? E esses processos muitas vezes geram subprocessos. Por exemplo, um webserver, ele pode subir e criar vários workers. E esses workers, esses forks, geram outros processos que são filhos desse processo principal. Então, quando eu tenho o meu namespace separado e eu tenho o meu cgroup criado, o que eu posso fazer? Eu posso fazer o seguinte, olha só, aplica esse meu cgroup para o meu processo 1. Acabou, galera. É, entre aspas, só fazer isso. Por que eu estou dizendo? Se você conseguir atribuir esse nosso processo número 1 para o meu C Group, o que vai acontecer?

**[06:09]** Todos os processos, filhos, incluindo o processo pai, que é o processo 1, eles vão ficar limitados na utilização de 50% do meu CPU com 100 megas de memória. É basicamente isso que a gente faz. No C Group, você registra qual é o ID do processo que você quer isolar. E aí, você isolando, você vai ter esse comportamento que a gente precisa. Então, isso aí é muito, mas muito importante, porque essa estrutura que você está vendo agora, a gente vai fazer ela na prática, tá? Por isso que pode parecer dois quadradinhos apenas aqui para você, mas essa atribuição que a gente faz, tá?

**[06:59]** Visualmente vai fazer sentido quando a gente colocar a mão no código, fechou? Então, agora chegou a hora de a gente colocar a mão no código. Fechou? Então, agora chegou a hora de a gente trabalhar com namespaces e cgroups na prática. E pra isso, a gente vai ter que ir pra tela da minha máquina virtual rodando o Ubuntu pra gente fazer todas essas nossas experiências. Então, vamos nessa.

---

← [Containers vs Maquinas virtuais](../m01-introducao-ao-mundo-dos-containers/f404-m01-a04-containers-vs-maquinas-virtuais.md) · [Criando ambiente isolado com unshare](../m01-introducao-ao-mundo-dos-containers/f404-m01-a06-criando-ambiente-isolado-com-unshare.md) →
